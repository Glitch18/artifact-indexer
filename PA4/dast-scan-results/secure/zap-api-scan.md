# ZAP Scanning Report

ZAP by [Checkmarx](https://checkmarx.com/).


## Summary of Alerts

| Risk Level | Number of Alerts |
| --- | --- |
| High | 0 |
| Medium | 0 |
| Low | 3 |
| Informational | 2 |




## Insights

| Level | Reason | Site | Description | Statistic |
| --- | --- | --- | --- | --- |
| Medium | Exceeded High | http://secure-api:8000 | Percentage of responses with status code 4xx | 98 % |
| Info | Informational | http://secure-api:8000 | Percentage of endpoints with content type application/json | 100 % |
| Info | Informational | http://secure-api:8000 | Percentage of endpoints with method DELETE | 3 % |
| Info | Informational | http://secure-api:8000 | Percentage of endpoints with method GET | 21 % |
| Info | Informational | http://secure-api:8000 | Percentage of endpoints with method POST | 72 % |
| Info | Informational | http://secure-api:8000 | Percentage of endpoints with method PUT | 2 % |
| Info | Informational | http://secure-api:8000 | Count of total endpoints | 168    |
| Info | Informational | http://spec-server:8000 | Percentage of responses with status code 2xx | 100 % |
| Info | Informational | http://spec-server:8000 | Percentage of endpoints with content type application/json | 100 % |
| Info | Informational | http://spec-server:8000 | Percentage of endpoints with method GET | 100 % |
| Info | Informational | http://spec-server:8000 | Count of total endpoints | 1    |







## Alerts

| Name | Risk Level | Number of Instances |
| --- | --- | --- |
| Cross-Origin-Resource-Policy Header Missing or Invalid | Low | 2 |
| Server Leaks Version Information via "Server" HTTP Response Header Field | Low | 1 |
| X-Content-Type-Options Header Missing | Low | 1 |
| A Client Error response code was returned by the server | Informational | 168 |
| Non-Storable Content | Informational | Systemic |




## Alert Detail



### [ Cross-Origin-Resource-Policy Header Missing or Invalid ](https://www.zaproxy.org/docs/alerts/90004/)



##### Low (Medium)

### Description

Cross-Origin-Resource-Policy header is an opt-in header designed to counter side-channels attacks like Spectre. Resource should be specifically set as shareable amongst different origins.

* URL: http://secure-api:8000/healthz
  * Node Name: `http://secure-api:8000/healthz`
  * Method: `GET`
  * Parameter: `Cross-Origin-Resource-Policy`
  * Attack: ``
  * Evidence: ``
  * Other Info: ``
* URL: http://spec-server:8000/openapi-secure.json
  * Node Name: `http://spec-server:8000/openapi-secure.json`
  * Method: `GET`
  * Parameter: `Cross-Origin-Resource-Policy`
  * Attack: ``
  * Evidence: ``
  * Other Info: ``


Instances: 2

### Solution

Ensure that the application/web server sets the Cross-Origin-Resource-Policy header appropriately, and that it sets the Cross-Origin-Resource-Policy header to 'same-origin' for all web pages.
'same-site' is considered as less secured and should be avoided.
If resources must be shared, set the header to 'cross-origin'.
If possible, ensure that the end user uses a standards-compliant and modern web browser that supports the Cross-Origin-Resource-Policy header (https://caniuse.com/mdn-http_headers_cross-origin-resource-policy).

### Reference


* [ https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cross-Origin-Embedder-Policy ](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cross-Origin-Embedder-Policy)


#### CWE Id: [ 693 ](https://cwe.mitre.org/data/definitions/693.html)


#### WASC Id: 14

#### Source ID: 3

### [ Server Leaks Version Information via "Server" HTTP Response Header Field ](https://www.zaproxy.org/docs/alerts/10036/)



##### Low (High)

### Description

The web/application server is leaking version information via the "Server" HTTP response header. Access to such information may facilitate attackers identifying other vulnerabilities your web/application server is subject to.

* URL: http://spec-server:8000/openapi-secure.json
  * Node Name: `http://spec-server:8000/openapi-secure.json`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `SimpleHTTP/0.6 Python/3.13.18`
  * Other Info: ``


Instances: 1

### Solution

Ensure that your web server, application server, load balancer, etc. is configured to suppress the "Server" header or provide generic details.

### Reference


* [ https://httpd.apache.org/docs/current/mod/core.html#servertokens ](https://httpd.apache.org/docs/current/mod/core.html#servertokens)
* [ https://learn.microsoft.com/en-us/previous-versions/msp-n-p/ff648552(v=pandp.10) ](https://learn.microsoft.com/en-us/previous-versions/msp-n-p/ff648552(v=pandp.10))
* [ https://www.troyhunt.com/shhh-dont-let-your-response-headers/ ](https://www.troyhunt.com/shhh-dont-let-your-response-headers/)


#### CWE Id: [ 497 ](https://cwe.mitre.org/data/definitions/497.html)


#### WASC Id: 13

#### Source ID: 3

### [ X-Content-Type-Options Header Missing ](https://www.zaproxy.org/docs/alerts/10021/)



##### Low (Medium)

### Description

The Anti-MIME-Sniffing header X-Content-Type-Options was not set to 'nosniff'. This allows older versions of Internet Explorer and Chrome to perform MIME-sniffing on the response body, potentially causing the response body to be interpreted and displayed as a content type other than the declared content type. Current (early 2014) and legacy versions of Firefox will use the declared content type (if one is set), rather than performing MIME-sniffing.

* URL: http://spec-server:8000/openapi-secure.json
  * Node Name: `http://spec-server:8000/openapi-secure.json`
  * Method: `GET`
  * Parameter: `x-content-type-options`
  * Attack: ``
  * Evidence: ``
  * Other Info: `This issue still applies to error type pages (401, 403, 500, etc.) as those pages are often still affected by injection issues, in which case there is still concern for browsers sniffing pages away from their actual content type.
At "High" threshold this scan rule will not alert on client or server error responses.`


Instances: 1

### Solution

Ensure that the application/web server sets the Content-Type header appropriately, and that it sets the X-Content-Type-Options header to 'nosniff' for all web pages.
If possible, ensure that the end user uses a standards-compliant and modern web browser that does not perform MIME-sniffing at all, or that can be directed by the web application/web server to not perform MIME-sniffing.

### Reference


* [ https://learn.microsoft.com/en-us/previous-versions/windows/internet-explorer/ie-developer/compatibility/gg622941(v=vs.85) ](https://learn.microsoft.com/en-us/previous-versions/windows/internet-explorer/ie-developer/compatibility/gg622941(v=vs.85))
* [ https://community.owasp.org/Security_Headers ](https://community.owasp.org/Security_Headers)


#### CWE Id: [ 693 ](https://cwe.mitre.org/data/definitions/693.html)


#### WASC Id: 15

#### Source ID: 3

### [ A Client Error response code was returned by the server ](https://www.zaproxy.org/docs/alerts/100000/)



##### Informational (High)

### Description

A response code of 422 was returned by the server.
This may indicate that the application is failing to handle unexpected input correctly.
Raised by the 'Alert on HTTP Response Code Error' script

* URL: http://secure-api:8000/api/v1/projects/project_id
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/file
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/file`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/file/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/file/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000
  * Node Name: `http://secure-api:8000`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://secure-api:8000/
  * Node Name: `http://secure-api:8000/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://secure-api:8000/2197309975579824039
  * Node Name: `http://secure-api:8000/2197309975579824039`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://secure-api:8000/api
  * Node Name: `http://secure-api:8000/api`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://secure-api:8000/api/
  * Node Name: `http://secure-api:8000/api/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://secure-api:8000/api/7030226296925643920
  * Node Name: `http://secure-api:8000/api/7030226296925643920`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1
  * Node Name: `http://secure-api:8000/api/v1`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/
  * Node Name: `http://secure-api:8000/api/v1/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/1204181406672249314
  * Node Name: `http://secure-api:8000/api/v1/1204181406672249314`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects%3Fkeyword=ZAP&dept_id=&lab_id=&course_id=&created_after=&created_before=&artifact_type=&limit=50&offset=0
  * Node Name: `http://secure-api:8000/api/v1/projects (artifact_type,course_id,created_after,created_before,dept_id,keyword,lab_id,limit,offset)`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/5781583860930591874
  * Node Name: `http://secure-api:8000/api/v1/projects/5781583860930591874`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/5304383947214837735
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/5304383947214837735`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/897792978412290300
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/897792978412290300`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/897792978412290300/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/897792978412290300/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/897792978412290300/4462931392857345143
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/897792978412290300/4462931392857345143`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/6316038242876346622
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/6316038242876346622`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/actuator/health
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/actuator/health`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/8322663627610516384
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/8322663627610516384`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/file
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/file`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/file/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/file/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/download
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/download`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/download/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/download/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/computeMetadata/v1/
  * Node Name: `http://secure-api:8000/computeMetadata/v1/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://secure-api:8000/latest/meta-data/
  * Node Name: `http://secure-api:8000/latest/meta-data/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://secure-api:8000/metadata/instance
  * Node Name: `http://secure-api:8000/metadata/instance`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://secure-api:8000/metadata/v1
  * Node Name: `http://secure-api:8000/metadata/v1`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://secure-api:8000/opc/v1/instance/
  * Node Name: `http://secure-api:8000/opc/v1/instance/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://secure-api:8000/opc/v2/instance/
  * Node Name: `http://secure-api:8000/opc/v2/instance/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://secure-api:8000/openstack/latest/meta_data.json
  * Node Name: `http://secure-api:8000/openstack/latest/meta_data.json`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects
  * Node Name: `http://secure-api:8000/api/v1/projects ()({title,description,members:[{id,role}],units:[{type,id}]})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/
  * Node Name: `http://secure-api:8000/api/v1/projects/ ()({title,description,members:[{id,role}],units:[{type,id}]})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("#set($engine=\"\")\n#set($proc=$engine.getClass().forName(\"java.lang.Runtime\").getRuntime().exec(\"sleep 15\"))\n#set($null=$proc.waitFor())\n${null}")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("#{%x(sleep 15)}")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("#{global.process.mainModule.require('child_process').execSync('sleep 15').toString()}")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("${@print(chr(122).chr(97).chr(112).chr(95).chr(116).chr(111).chr(107).chr(101).chr(110))}")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("${@print(chr(122).chr(97).chr(112).chr(95).chr(116).chr(111).chr(107).chr(101).chr(110))}\\")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("${__import__(\"subprocess\").check_output(\"sleep 15\", shell=True)}")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("'")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("'(")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("';print(chr(122).chr(97).chr(112).chr(95).chr(116).chr(111).chr(107).chr(101).chr(110));$var='")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("+response.write({0}*{1})+")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("3342084297257731032.owasp.org")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("5;URL='https://3342084297257731032.owasp.org'")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("5;URL='https://3342084297257731032.owasp.org/?John Doe'")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()(";")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()(";print(chr(122).chr(97).chr(112).chr(95).chr(116).chr(111).chr(107).chr(101).chr(110));")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("<!--")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("<!--#EXEC cmd=\"dir \\\"-->")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("<!--#EXEC cmd=\"ls /\"-->")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("<")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("<#assign ex=\"freemarker.template.utility.Execute\"?new()> ${ ex(\"sleep 15\") }")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("<%= global.process.mainModule.require('child_process').execSync('sleep 15').toString()%>")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("<%=%x(sleep 15)%>")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("<xsl:value-of select=\"document('http://secure-api:22')\"/>")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("<xsl:value-of select=\"php:function('exec','erroneous_command 2>&amp;1')\"/>")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("<xsl:value-of select=\"system-property('xsl:vendor')\"/>")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("<xsl:value-of select=\"system-property('xsl:vendor')\"/><!--")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("<xsl:variable name=\"rtobject\" select=\"runtime:getRuntime()\"/>\n<xsl:variable name=\"process\" select=\"runtime:exec($rtobject,'erroneous_command')\"/>\n<xsl:variable name=\"waiting\" select=\"process:waitFor($process)\"/>\n<xsl:value-of select=\"$process\"/>")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe AND 1=1 -- ")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe AND 1=2 -- ")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe OR 1=1 -- ")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe UNION ALL select NULL -- ")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe&cat /etc/passwd&")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe&type %SYSTEMROOT%\\win.ini")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe' AND '1'='1' -- ")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe' AND '1'='2' -- ")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe' OR '1'='1' -- ")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe' UNION ALL select NULL -- ")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe'")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe'&cat /etc/passwd&'")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe'&type %SYSTEMROOT%\\win.ini&'")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe'(")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe') UNION ALL select NULL -- ")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe';cat /etc/passwd;'")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe';get-help")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe'|type %SYSTEMROOT%\\win.ini")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe) UNION ALL select NULL -- ")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe;")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe;cat /etc/passwd;")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe;get-help #")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe;get-help")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe\" UNION ALL select NULL -- ")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe\"")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe\"&cat /etc/passwd&\"")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe\"&type %SYSTEMROOT%\\win.ini&\"")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe\";cat /etc/passwd;\"")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe\";get-help")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe\"|type %SYSTEMROOT%\\win.ini")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe|type %SYSTEMROOT%\\win.ini")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("Set-cookie: Tamper=3d754a3e-cb23-495f-898b-582744205ab1")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("URL='http://3342084297257731032.owasp.org'")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("ZAP %1!s%2!s%3!s%4!s%5!s%6!s%7!s%8!s%9!s%10!s%11!s%12!s%13!s%14!s%15!s%16!s%17!s%18!s%19!s%20!s%21!n%22!n%23!n%24!n%25!n%26!n%27!n%28!n%29!n%30!n%31!n%32!n%33!n%34!n%35!n%36!n%37!n%38!n%39!n%40!n\n")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("ZAP")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("ZAP%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s\n")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("\"")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("\"'")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("\"+response.write(74,197*280,547)+\"")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("\"/><xsl:value-of select=\"system-property('xsl:vendor')\"/><!--")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("\";print(chr(122).chr(97).chr(112).chr(95).chr(116).chr(111).chr(107).chr(101).chr(110));$var=\"")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("\"><!--#EXEC cmd=\"dir \\\"--><")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("\"><!--#EXEC cmd=\"ls /\"--><")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("]]>")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("any?\nSet-cookie: Tamper=3d754a3e-cb23-495f-898b-582744205ab1")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("any?\r\nSet-cookie: Tamper=3d754a3e-cb23-495f-898b-582744205ab1")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("any?\r\nSet-cookie: Tamper=3d754a3e-cb23-495f-898b-582744205ab1\r\n")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("any\nSet-cookie: Tamper=3d754a3e-cb23-495f-898b-582744205ab1")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("any\r\nSet-cookie: Tamper=3d754a3e-cb23-495f-898b-582744205ab1")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("any\r\nSet-cookie: Tamper=3d754a3e-cb23-495f-898b-582744205ab1\r\n")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("cat /etc/passwd")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("get-help")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("http://\\3342084297257731032.owasp.org")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("http://www.google.com")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("http://www.google.com/")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("http://www.google.com/search?q=ZAP")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("http://www.google.com:80/")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("http://www.google.com:80/search?q=ZAP")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("https://3342084297257731032%2eowasp%2eorg")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("https://3342084297257731032.owasp.org")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("https://3342084297257731032.owasp.org/?John Doe")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("https://\\3342084297257731032.owasp.org")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("response.write(74,197*280,547)")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("system-property('xsl:vendor')/>")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("type %SYSTEMROOT%\\win.ini")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("www.google.com")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("www.google.com/")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("www.google.com/search?q=ZAP")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("www.google.com:80/")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("www.google.com:80/search?q=ZAP")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("yIsGAlSZnJrKIZROSTbsqOeRSaYiEiomTvuyOPmBlEKGaPJtWKeFMRrOxMONfSijHfHmmgSUfTeWElaXlwCniBunOSXCJvKNAaBqjdymPeslLIcTCnoLfWkfUCKkIKMORVlRmPbxqeaXwgqvbVBsquubTIuenByrhcDTDEwGYmSuVEiOExlfxLqaLeHRHTqhEQwUIRVHBYMTNKLmkVwcDPtRjRShlDgekdqkjHtSbYfQXgJRkIBEvWJZINaySZJLgjmIvRYOaudHUwNhYvoCaptpPbQjSlugtDQVamVnwtkwNZlWRRlWPRIAuuPHBCPLOpdBcrkefYJsxnEhniKRInhkFXlOycyiQFFnItUcGlwUoDfGAjrrYtZkwgDYkHgaTMDPfpbQaXIxZMWbCplhbRobYtERLbAIKDVowrYONOGIaMXFhDCTahVMdkaSNMCQVNvGxnrLIdwjKokvjkYHHGfeWquSYctkqjZlFwJUiHDPhHinPxMOQLTwpEMKTvD)`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("zj 8571*1720 zj")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("zj#set($x=7414*6617)${x}zj")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("zj#{5023*9866}zj")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("zj${3081*9432}zj")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("zj<%=6592*4709%>zj")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("zj<p th:text=\"${5529*4838}\"></p>zj")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("zj{#7244*7590}zj")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("zj{2051*8472}zj")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("zj{@7698*2435}zj")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("zj{@math key=\"2463\" method=\"multiply\" operand=\"4780\"/}zj")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("zj{{37120|add:31840}}zj")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("zj{{9441*7507}}zj")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("zj{{=6066*1978}}zj")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("zj{{print \"8428\" \"1568\"}}zj")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("{system(\"sleep 15\")}")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("{{= global.process.mainModule.require('child_process').execSync('sleep 15').toString() }}")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("{{\"\".__class__.__mro__[1].__subclasses__()[157].__repr__.__globals__.get(\"__builtins__\").get(\"__import__\")(\"subprocess\").check_output(\"sleep 15\")}}")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("{{__import__(\"subprocess\").check_output(\"sleep 15\", shell=True)}}")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("{{range.constructor(\"return eval(\\\"global.process.mainModule.require('child_process').execSync('sleep 15').toString()\\\")\")()}}")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/file
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/file ()(multipart:file)`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/file/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/file/ ()(multipart:file)`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id ()({title,description,members:[{id,role}],units:[{type,id}]})`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/ ()({title,description,members:[{id,role}],units:[{type,id}]})`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()({})`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/ ()({})`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``


Instances: 168

### Solution



### Reference



#### CWE Id: [ 388 ](https://cwe.mitre.org/data/definitions/388.html)


#### WASC Id: 20

#### Source ID: 4

### [ Non-Storable Content ](https://www.zaproxy.org/docs/alerts/10049/)



##### Informational (Medium)

### Description

The response contents are not storable by caching components such as proxy servers. If the response does not contain sensitive, personal or user-specific information, it may benefit from being stored and cached, to improve performance.

* URL: http://secure-api:8000/api/v1/projects/project_id
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `DELETE `
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id/artifacts/manuscripts/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `no-store`
  * Other Info: ``
* URL: http://secure-api:8000/healthz
  * Node Name: `http://secure-api:8000/healthz`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `no-store`
  * Other Info: ``
* URL: http://spec-server:8000/openapi-secure.json
  * Node Name: `http://spec-server:8000/openapi-secure.json`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `authorization:`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects
  * Node Name: `http://secure-api:8000/api/v1/projects ()({title,description,members:[{id,role}],units:[{type,id}]})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `no-store`
  * Other Info: ``
* URL: http://secure-api:8000/api/v1/projects/project_id
  * Node Name: `http://secure-api:8000/api/v1/projects/project_id ()({title,description,members:[{id,role}],units:[{type,id}]})`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `PUT `
  * Other Info: ``

Instances: Systemic


### Solution

The content may be marked as storable by ensuring that the following conditions are satisfied:
The request method must be understood by the cache and defined as being cacheable ("GET", "HEAD", and "POST" are currently defined as cacheable)
The response status code must be understood by the cache (one of the 1XX, 2XX, 3XX, 4XX, or 5XX response classes are generally understood)
The "no-store" cache directive must not appear in the request or response header fields
For caching by "shared" caches such as "proxy" caches, the "private" response directive must not appear in the response
For caching by "shared" caches such as "proxy" caches, the "Authorization" header field must not appear in the request, unless the response explicitly allows it (using one of the "must-revalidate", "public", or "s-maxage" Cache-Control response directives)
In addition to the conditions above, at least one of the following conditions must also be satisfied by the response:
It must contain an "Expires" header field
It must contain a "max-age" response directive
For "shared" caches such as "proxy" caches, it must contain a "s-maxage" response directive
It must contain a "Cache Control Extension" that allows it to be cached
It must have a status code that is defined as cacheable by default (200, 203, 204, 206, 300, 301, 404, 405, 410, 414, 501).

### Reference


* [ https://datatracker.ietf.org/doc/html/rfc7234 ](https://datatracker.ietf.org/doc/html/rfc7234)
* [ https://datatracker.ietf.org/doc/html/rfc7231 ](https://datatracker.ietf.org/doc/html/rfc7231)
* [ https://www.w3.org/Protocols/rfc2616/rfc2616-sec13.html ](https://www.w3.org/Protocols/rfc2616/rfc2616-sec13.html)


#### CWE Id: [ 524 ](https://cwe.mitre.org/data/definitions/524.html)


#### WASC Id: 13

#### Source ID: 3


