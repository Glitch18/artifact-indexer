// AI Contribution Weight: 100% AI Generated / 0% Human Refactored; review pending.
using System.Security.Cryptography;
using System.Text;

namespace ResourceHub.Api.Security;

/// <summary>Application encryption for license keys. Single active key; fresh PA3 DB only.</summary>
public static class FieldVault
{
    private static byte[]? key;
    public static void Initialize(string path)
    {
        key = File.ReadAllBytes(path);
        if (key.Length != 32) throw new InvalidOperationException("32-byte encryption key required");
    }
    private static byte[] Key => key ?? throw new InvalidOperationException("Encryption key not loaded");
    public static string Seal(string value, Guid id, Guid assetId)
    {
        var nonce = RandomNumberGenerator.GetBytes(12);
        var data = Encoding.UTF8.GetBytes(value);
        var cipher = new byte[data.Length];
        var tag = new byte[16];
        using var aes = new AesGcm(Key, 16);
        aes.Encrypt(nonce, data, cipher, tag, Encoding.UTF8.GetBytes($"license:{id}:{assetId}:v1"));
        return "v1:" + Convert.ToBase64String([.. nonce, .. tag, .. cipher]);
    }
    public static string Open(string value, Guid id, Guid assetId)
    {
        if (!value.StartsWith("v1:", StringComparison.Ordinal)) throw new CryptographicException("Invalid envelope");
        var data = Convert.FromBase64String(value[3..]);
        if (data.Length < 28) throw new CryptographicException("Invalid envelope");
        var plain = new byte[data.Length - 28];
        using var aes = new AesGcm(Key, 16);
        aes.Decrypt(data.AsSpan(0, 12), data.AsSpan(28), data.AsSpan(12, 16), plain, Encoding.UTF8.GetBytes($"license:{id}:{assetId}:v1"));
        return Encoding.UTF8.GetString(plain);
    }
    public static string Fingerprint(string value)
    {
        // Derive a separate, purpose-specific MAC key; never use raw encryption key as the MAC key.
        var macKey = HMACSHA256.HashData(Key, Encoding.UTF8.GetBytes("pa3:license-fingerprint:v1"));
        return Convert.ToHexString(HMACSHA256.HashData(macKey, Encoding.UTF8.GetBytes(value)));
    }
}
