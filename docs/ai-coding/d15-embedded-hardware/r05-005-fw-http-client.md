---
title: "CoAP/Thread项目固件 HTTP/HTTPS 客户端指南"
description: "实现 esp_http_client/curl 风格请求：TLS、超时、重试、分块与错误处理；结合 CoAP 与 Thread/Matter 入网（ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d15", "嵌入式与硬件开发场景", "coap-thread", "topic/coap", "topic/thread"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
manual_ref: "CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11、Content-Format=12、Uri-Query=15、Block2=23、Block1=27；802.15.4 信道 11–26"
sources:
  - "RFC 7252 CoAP · https://www.rfc-editor.org/rfc/rfc7252.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF OpenThread 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenThread CLI 参考 · https://openthread.io/reference/cli/index · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenThread Thread 入门 · https://openthread.io/guides/thread-primer · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "CSA Matter 概览 · https://csa-iot.org/all-solutions/matter/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# CoAP/Thread项目固件 HTTP/HTTPS 客户端指南

「CoAP/Thread项目固件 HTTP/HTTPS 客户端指南」不假设读者已记住手册细节，因此把对象「CoAP 与 Thread/Matter 入网」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D15-new-005）。本页按固件 HTTP/HTTPS 客户端组织：验收命令为 `curl -v --max-time 10 https://httpbin.org/status/500`，通过标准为「状态码/超时/重试处理完整」，核验日期 2026-12-16；算例口径种子 5647 示例：帧长 15 B、CRC16=0x575F、RSSI -77 dBm、退避 4 s、输入约 367 token/输出约 487 token（示例单价折算 USD 0.000695）。

## 对象、参数与验收锚点：CoAP/Thread项目固件 HTTP…（D15-new-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | CoAP 与 Thread/Matter 入网 · 记录 D15-new-005 |
| 主题焦点 | 实现 esp_http_client/curl 风格请求：TLS、超时、重试、分块与错误处理；结合 CoAP 与 Thread/Matter 入网（ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4)… · 记录 D15-new-005 |
| 关键参数/锚点 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta… · 记录 D15-new-005 |
| 寄存器/环境/约束 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… · 记录 D15-new-005 |
| 主验证命令 | `curl -v --max-time 10 https://httpbin.org/status/500` · 记录 D15-new-005 |
| 验收指标 | 状态码/超时/重试处理完整 · 记录 D15-new-005 |
| 适用版本/核验日期 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840…；核验日期：2026-12-16 · 记录 D15-new-005 |

## 寄存器与命令速查：CoAP/Thread项目固件 HTTP…（D15-new-005）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840 (Thread+BLE) / nRF52833 | 页面对象 CoAP/Thread（D15-new-005） |
| 关键参数与范围 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进… | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 2.4 GHz 天线匹配、32 MHz 晶振、Thread Border Router 以太网/Wi-Fi 回程、nRF52840 USB CDC 日志 | 按板级设计与数据手册检查 |
| 常用命令 | ot-ctl state ; ot-ctl dataset active -x ; ot-ctl ifconfig up && ot-ctl thread start | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (2330) openthread: State: detached -> child ; I (5001) ot: radio: channel=15 panid=0x1a2b ; W (8000) coap: retransmission #4 timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | OpenThread CLI 节点 + ot-br-posix border router + Wireshark（802.15.4 抓包） + Python aiocoap 客户端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5647 示例：帧长 15 B、CRC16=0x575F、RSSI -77 dBm、退避 4 s、输入约 367 token/输出约 487 token（示例单价折算 USD 0.000695） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | rfc7252；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D15-new-005 的版本、链接与复查周期 |

## 核验事实列表（D15-new-005）

- **事实 1：** 配置 URL（https）、方法、超时、header、事件回调与证书 bundle/SNI。（D15-new-005）
- **事实 2：** 处理分块/大响应（流式写入或限长），设置最大响应体防止内存耗尽。（D15-new-005）
- **事实 3：** 区分可重试（超时/5xx）与不可重试（4xx/证书），实现退避重试。（D15-new-005）
- **事实 4：** HTTP 状态码、Content-Length 与错误日志记录，禁止把 token 打日志。（D15-new-005）
- **事实 5：** CoAP 固定报头 4 字节：Ver(2 bit)=01、Type(2 bit)、TKL(4 bit)、Code(8 bit)、Message ID(16 bit)，随后是 0–8 字节 Token 与选项。（D15-new-005）
- **事实 6：** CoAP GET 的 Code 为 0.01（0x01），2.05 Content 为 0x45，4.04 Not Found 为 0x84；Code 采用 3 位 class + 5 位 detail。（D15-new-005）
- **事实 7：** CoAP 选项 delta 编码：nibble 0–12 直接表示，13 表示后跟 1 字节加 13，14 表示后跟 2 字节加 269，15 为保留值（报文格式错误）。（D15-new-005）
- **事实 8：** CoAP Uri-Path 选项号为 11 且每个路径段一个选项，Content-Format 为 12，Uri-Query 为 15，Block2 为 23，Block1 为 27。（D15-new-005）
- **事实 9：** 实现 esp_http_client/curl 风格请求：TLS、超时、重试、分块与错误处理：本页采用 CoAP 与 Thread/Matter 入网作为落地对象，示例值均标注条件（D15-new-005）
- **事实 10：** 种子 5647 示例：帧长 15 B、CRC16=0x575F、RSSI -77 dBm、退避 4 s、输入约 367 token/输出约 487 token（示例单价折算 USD 0.000695）（D15-new-005）

## 工程边界与上下文：CoAP/Thread项目固件 HTTP…（D15-new-005）

阅读「CoAP/Thread项目固件 HTTP/HTTPS 客户端指南」（D15-new-005）前先确认 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…，再按固件 HTTP/HTTPS 客户端收集证据并运行 `curl -v --max-time 10 https://httpbin.org/status/500`。（记录 S5647-1030/1） 验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查。（记录 S5647-1030/2）

检查 D15-new-005 时不要漏掉：CoAP GET 的 Code 为 0.01（0x01），2.05 Content 为 0x45，4.04 Not Found 为 0x84；Code 采用 3 位 class + 5 位 detail。（D15-new-005）；把它对应到编号 S5647-1030 的命令输出。具体到 D15-new-005：CoAP Uri-Path 选项号为 11 且每个路径段一个选项，Content-Format 为 12，Uri-Query 为 15，Block2 为 23，Block1 为 27。（D15-new-005）。现场核对项（D15-new-005）：种子 5647 示例：帧长 15 B、CRC16=0x575F、RSSI -77 dBm、退避 4 s、输入约 367 token/输出约 487 token（示例单价折算 USD 0.000695）（D15-new-005），同时保留 S5647-1030 的原始输出。

把上述事实落到 CoAP 与 Thread/Matter 入网场景：CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留，最终以 `curl -v --max-time 10 https://httpbin.org/status/500` 输出复核（D15-new-005 / S5647-1030）（补充：见「CoAP/Thread项目固件 HTTP/HTTPS 客户端指南」）。另一条可核验信息：CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进 5 MHz；它决定 CoAP 与 Thread/Matter 入网的排错顺序与回退点（D15-new-005 / S5647-1030）。编号 S5647-1030（D15-new-005）的算例条件：CRC16=0x575F，帧长 15 B，信号 -77 dBm，重试退避 4 s，预算 367+487 token（USD 0.000695）。

事实依据来自 RFC 7252 CoAP 与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…（补充：见「CoAP/Thread项目固件 HTTP/HTTPS 客户端指南」）。（记录 S5647-1030/3） 本页 D15-new-005 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S5647-1030/4）

围绕 D15-new-005，典型故障现象：ot-ctl state 一直是 detached；该条对应记录编号 S5647-1030。从 CoAP 与 Thread/Matter 入网的观测点出发，典型故障现象：节点加入后 1 min 内掉线；D15-new-005 的复跑结果记入 S5647-1030。现场核对项（D15-new-005）：日志样例：I (5001) ot: radio: channel=15 panid=0x1a2b，同时保留 S5647-1030 的原始输出。对 D15-new-005 的预算口径（S5647-1030）：输入 367 token、输出 487 token、折算 USD 0.000695；伴随 0x575F/15 B/-77 dBm/4 s 的复算参数。

页面 D15-new-005 面向需要交付结果的读者：核心是 CoAP 与 Thread/Matter 入网的固件 HTTP/HTTPS 客户端，参数按 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta… 核对，种子 5647 示例：帧长 15 B、CRC16=0x575F、RSSI -77 dBm、退避 4 s、输入约 367 token/输出约 487 token（示例单价折算 USD 0.000695）。（记录 S5647-1030/5） 编号 S5647-1030（D15-new-005）的算例条件：CRC16=0x575F，帧长 15 B，信号 -77 dBm，重试退避 4 s，预算 367+487 token（USD 0.000695）。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「CoAP/Thread项目固件 HTTP/HTTPS 客户端指南」）。（记录 S5647-1030/6）

将 TLS 未校验证书/未同步时间列为 D15-new-005 的必填证据（编号 S5647-1030）。结合固件 HTTP/HTTPS 客户端，状态码/超时/重试处理完整；若与预期不符，按 S5647-1030 回到原始证据定位（D15-new-005）。记录 D15-new-005 的关键前提：实现流式读取与超时/重试；对应 S5647-1030 的证据文件。

## 实践要点速览（8 条）（D15-new-005）

1. **范围与完成定义。** 处理「CoAP/Thread项目固件 HTTP/HTTPS 客户端指南」时先固定完成定义：以 `curl -v --max-time 10 https://httpbin.org/status/500` 复跑并满足「状态码/超时/重试处理完整」，改动范围限定在 CoAP 与 Thread/Matter 入网，不顺手修改无关模块。记录 D15-new-005：对象 CoAP 与 Thread/Matter 入网，方法固件 HTTP/HTTPS 客户端，验收命令 `curl -v --max-time 10 https://httpbin.org/status/500`。
2. **输入证据与上下文。** 把 RFC 7252 CoAP 的适用版本、章节与本地 `curl -v --max-time 10 https://httpbin.org/status/500` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 fw-http-client，来源锚点 RFC 7252 CoAP，算例/预算种子 5647 示例：帧长 15 B、CRC16=0x575F、RSSI -77 dBm、退避 4 s、输入约 367 token/输出约 487 token（示例单价折算 USD 0.000695）。
3. **事实参数与口径。** 参数与寄存器以 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项… 为准，写清单位、位宽与条件（如 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…）；涉及写 1 清除/只读位需回读确认。核验口径 D15-new-005：CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…；寄存器/字段 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D15-new-005：先执行 `curl -v --max-time 10 https://httpbin.org/status/500` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖状态码/超时/重试处理完整与异常路径；保留 `curl -v --max-time 10 https://httpbin.org/status/500` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D15-new-005）：状态码/超时/重试处理完整；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D15-new-005）：响应无限大撑爆内存；次级风险 TLS 未校验证书/未同步时间。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D15-new-005）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D15-new-005）：下次重跑 `curl -v --max-time 10 https://httpbin.org/status/500`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D15-new-005）

以下命令按 CoAP 与 Thread/Matter 入网与固件 HTTP/HTTPS 客户端的路径改写后执行，输出与版本需保存到证据目录（记录 D15-new-005）。

```bash
curl -v --max-time 10 https://httpbin.org/status/500
openssl s_client -connect api.example:443 -servername api.example -showcerts
idf.py -p /dev/ttyUSB0 monitor
ot-ctl state
ot-ctl dataset active -x
# 证据保存与校验：种子 5647 示例：帧长 15 B、CRC16=0x575F、RSSI -77 dBm、退避 4 s、输入约 367 token/输出约 487 token（示例单价折算 USD 0.000695）
sha256sum evidence_D15-new-005.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D15-new-005）

```json
{
  "topic": "fw-http-client",
  "domain": "coap-thread",
  "steps": [
    "配置客户端与 TLS（esp_crt_bundle_attach）。",
    "实现流式读取与超时/重试。"
  ],
  "checks": [
    "状态码/超时/重试处理完整",
    "流式/限长防止 OOM",
    "TLS 校验开启"
  ],
  "source": "RFC 7252 CoAP",
  "verified_at": "2026-12-16"
}
```

## 检查维度对照（D15-new-005）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「CoAP/Thread项目固件 HTTP/HTTPS…」核对：节点 detached | 网络密钥/PAN ID/信道与网络不一致或距离过远 | ot-ctl dataset active -x + 对比 leader | dataset 六元组一致且 child table 可见节点 |
| 检查维度 2 | 「CoAP/Thread项目固件 HTTP/HTTPS…」核对：CoAP 超时 | Message ID/Token 未匹配或 UDP 端口被过滤 | 抓包 5683 + netstat | CON 报文收到同 MID 的 ACK |
| 检查维度 3 | 「CoAP/Thread项目固件 HTTP/HTTPS…」核对：CoAP 4.04 | Uri-Path 选项分段与资源注册不一致 | 抓取请求字节 + 服务端路由表 | 各 Uri-Path 段按顺序拼接后匹配资源 |
| 检查维度 4 | 「CoAP/Thread项目固件 HTTP/HTTPS…」核对：状态码/超时/重试处理完整 | 是否满足「状态码/超时/重试处理完整」 | 命令 `curl -v --max-time 10 https://httpbin.org … | 通过 / 需复核（D15-new-005） |
| 检查维度 5 | 「CoAP/Thread项目固件 HTTP/HTTPS…」核对：流式/限长防止 OOM | 是否满足「流式/限长防止 OOM」 | 命令 `curl -v --max-time 10 https://httpbin.org … | 通过 / 需复核（D15-new-005） |

## token/重试预算表（D15-new-005）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 367 token / 输出约 487 token | 按示例单价折算 USD 0.000695；种子 5647 示例：帧长 15 B、CRC16=0x575F、RSSI -77 dBm、退避 4 s、输入约 367 token/输出约 487 token（示例单价折算 USD 0.000695） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -77 dBm，帧长 15 B，CRC16=0x575F | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D15-new-005 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D15-new-005）

- **误区 1：** 把「响应无限大撑爆内存」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D15-new-005）。纠正：TLS 未校验证书/未同步时间（记录 D15-new-005）。
- **误区 2：** 未核对版本与来源就引用参数：RFC 7252 CoAP 的适用版本/章节需与 CoAP 与 Thread/Matter 入网匹配（D15-new-005）。纠正：4xx 也无限重试（记录 D15-new-005）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 TLS 未校验证书/未同步时间，必须保留失败输出与 diff（D15-new-005）。纠正：请求头打印 Authorization（记录 D15-new-005）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5647 示例：帧长 15 B、CRC16=0x575F、RSSI -77 dBm、退避 4 s、输入约 367 token/输出约 487 token（示例单价折算 USD 0.000695） 仅作口径说明，上板需仪器与环境记录（D15-new-005）。纠正：Thread 数据集（信道/PAN ID/网络密钥）不一致（记录 D15-new-005）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D15-new-005）。纠正：CoAP 选项 delta 编码错误导致解析失败（记录 D15-new-005）。

## 验收核对表（D15-new-005）

- [ ] 状态码/超时/重试处理完整（D15-new-005）
- [ ] 流式/限长防止 OOM（D15-new-005）
- [ ] TLS 校验开启（D15-new-005）
- [ ] 日志无 token（D15-new-005）
- [ ] 节点 60 s 内 attach 成功且 state=child/router（D15-new-005）
- [ ] CoAP GET 在 2 s 内收到 2.05（D15-new-005）
- [ ] 已保存 `curl -v --max-time 10 https://httpbin.org/status/500` 的原始输出、退出码与版本/日期（2026-12-16）（D15-new-005）
- [ ] 已核对 RFC 7252 CoAP 的适用版本/章节并标注来源（D15-new-005）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D15-new-005）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D15-new-005）

## 相关条目（D15-new-005）

- 配套深化页：[r05-deepen-005-fw-http-client-cross-tool.md](r05-deepen-005-fw-http-client-cross-tool.md)
- 同模块关联：[r05-012-fw-esp-now-mesh.md](r05-012-fw-esp-now-mesh.md)
- 跨模块阅读 D18：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D17）：[r05-001-mqtt-remlen.md](../d17-case-studies/r05-001-mqtt-remlen.md)
- 跨模块入口（D20）：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)

## 引用来源与核验（D15-new-005）

以下来源用于「CoAP/Thread项目固件 HTTP/HTTPS 客户端指南」 口径核对（记录 D15-new-005），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- RFC 7252 CoAP：[https://www.rfc-editor.org/rfc/rfc7252.html](https://www.rfc-editor.org/rfc/rfc7252.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-005）
- ESP-IDF OpenThread 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-005）
- OpenThread CLI 参考：[https://openthread.io/reference/cli/index](https://openthread.io/reference/cli/index)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-005）
- OpenThread Thread 入门：[https://openthread.io/guides/thread-primer](https://openthread.io/guides/thread-primer)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-005）
- CSA Matter 概览：[https://csa-iot.org/all-solutions/matter/](https://csa-iot.org/all-solutions/matter/)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-005）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-005）

---

**上一篇**：[专题：固件 LwIP Socket 服务（Wi-Fi 配网）](./r05-004-fw-lwip-socket.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[固件 OTA 升级实现：抓包分析实战](./r05-006-fw-ota-update.md)
