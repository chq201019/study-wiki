---
title: "日志与数据脱敏清单——面向CoAP/Thread的操作与验收"
description: "日志/抓包/上下文包提交前脱敏检查清单；结合 CoAP 与 Thread/Matter 入网（ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d18", "清单与模板库", "coap-thread", "topic/coap", "topic/thread"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "RFC 7252 CoAP · https://www.rfc-editor.org/rfc/rfc7252.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF OpenThread 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenThread CLI 参考 · https://openthread.io/reference/cli/index · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenThread Thread 入门 · https://openthread.io/guides/thread-primer · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "CSA Matter 概览 · https://csa-iot.org/all-solutions/matter/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 日志与数据脱敏清单——面向CoAP/Thread的操作与验收

「日志与数据脱敏清单——面向CoAP/Thread的操作与验收」不假设读者已记住手册细节，因此把对象「CoAP 与 Thread/Matter 入网」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D18-new-008）。本页按日志与数据脱敏清单组织：验收命令为 `grep -nEi 'password|token|secret|BEGIN .*PRIVATE KEY' pack/*.log`，通过标准为「正则扫描 0 命中」，核验日期 2026-12-16；算例口径种子 8965 示例：帧长 93 B、CRC16=0x9375、RSSI -40 dBm、退避 1 s、输入约 885 token/输出约 445 token（示例单价折算 USD 0.000799）。

## 事实与参数锚点：日志与数据脱敏清单——面向CoAP…（D18-new-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | CoAP 与 Thread/Matter 入网 · 记录 D18-new-008 |
| 主题焦点 | 日志/抓包/上下文包提交前脱敏检查清单；结合 CoAP 与 Thread/Matter 入网（ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4)… · 记录 D18-new-008 |
| 关键参数/锚点 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta… · 记录 D18-new-008 |
| 寄存器/环境/约束 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… · 记录 D18-new-008 |
| 主验证命令 | `grep -nEi 'password\|token\|secret\|BEGIN .*PRIVATE KEY' pack/*.log` · 记录 D18-new-008 |
| 验收指标 | 正则扫描 0 命中 · 记录 D18-new-008 |
| 适用版本/核验日期 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840…；核验日期：2026-12-16 · 记录 D18-new-008 |

## 寄存器与命令速查：日志与数据脱敏清单——面向CoAP…（D18-new-008）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840 (Thread+BLE) / nRF52833 | 页面对象 CoAP/Thread（D18-new-008） |
| 关键参数与范围 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进… | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 2.4 GHz 天线匹配、32 MHz 晶振、Thread Border Router 以太网/Wi-Fi 回程、nRF52840 USB CDC 日志 | 按板级设计与数据手册检查 |
| 常用命令 | ot-ctl state ; ot-ctl dataset active -x ; ot-ctl ifconfig up && ot-ctl thread start | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (2330) openthread: State: detached -> child ; I (5001) ot: radio: channel=15 panid=0x1a2b ; W (8000) coap: retransmission #4 timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | OpenThread CLI 节点 + ot-br-posix border router + Wireshark（802.15.4 抓包） + Python aiocoap 客户端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8965 示例：帧长 93 B、CRC16=0x9375、RSSI -40 dBm、退避 1 s、输入约 885 token/输出约 445 token（示例单价折算 USD 0.000799） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | rfc7252；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D18-new-008 的版本、链接与复查周期 |

## 数据与来源事实（D18-new-008）

- **事实 1：** 敏感模式：password/passwd/token/secret/private key/Authorization/Cookie、Wi-Fi 密码、MQTT 口令、设备密钥。（D18-new-008）
- **事实 2：** 个人信息/标识：完整 MAC、IMEI、公网 IP、客户名称/SSID 敏感名。（D18-new-008）
- **事实 3：** 检查方法：正则扫描 + 人工抽查 + 确认脱敏后仍可定位故障。（D18-new-008）
- **事实 4：** 记录脱敏人/时间/工具版本与残留风险。（D18-new-008）
- **事实 5：** CoAP 固定报头 4 字节：Ver(2 bit)=01、Type(2 bit)、TKL(4 bit)、Code(8 bit)、Message ID(16 bit)，随后是 0–8 字节 Token 与选项。（D18-new-008）
- **事实 6：** CoAP GET 的 Code 为 0.01（0x01），2.05 Content 为 0x45，4.04 Not Found 为 0x84；Code 采用 3 位 class + 5 位 detail。（D18-new-008）
- **事实 7：** CoAP 选项 delta 编码：nibble 0–12 直接表示，13 表示后跟 1 字节加 13，14 表示后跟 2 字节加 269，15 为保留值（报文格式错误）。（D18-new-008）
- **事实 8：** CoAP Uri-Path 选项号为 11 且每个路径段一个选项，Content-Format 为 12，Uri-Query 为 15，Block2 为 23，Block1 为 27。（D18-new-008）
- **事实 9：** 日志/抓包/上下文包提交前脱敏检查清单：本页采用 CoAP 与 Thread/Matter 入网作为落地对象，示例值均标注条件（D18-new-008）
- **事实 10：** 种子 8965 示例：帧长 93 B、CRC16=0x9375、RSSI -40 dBm、退避 1 s、输入约 885 token/输出约 445 token（示例单价折算 USD 0.000799）（D18-new-008）

## 场景说明与限制条件：日志与数据脱敏清单——面向CoAP…（D18-new-008）

D18-new-008 把「日志与数据脱敏清单——面向CoAP/Thread的操作与验收」当作可验证工程：对象 CoAP 与 Thread/Matter 入网，方法日志与数据脱敏清单，预算口径种子 8965 示例：帧长 93 B、CRC16=0x9375、RSSI -40 dBm、退避 1 s、输入约 885 token/输出约 445 token（示例单价折算 USD 0.000799）。（记录 S8965-5710/1） 事实依据来自 RFC 7252 CoAP 与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…。（记录 S8965-5710/2）

对 D18-new-008 的验收而言，日志样例：I (5001) ot: radio: channel=15 panid=0x1a2b；核对通过后登记 S8965-5710。围绕 D18-new-008，只脱敏日志不脱敏 pcap；该条对应记录编号 S8965-5710。对 D18-new-008 而言，替换为替换标记并复核 0 命中，这是后续判定与回归的依据（S8965-5710）。

结合日志与数据脱敏清单，敏感模式：password/passwd/token/secret/private key/Authorization/Cookie、Wi-Fi 密码、MQTT 口令、设备密钥。（D18-new-008）；若与预期不符，按 S8965-5710 回到原始证据定位（D18-new-008）。结合 CoAP 与 Thread/Matter 入网的现场条件，检查方法：正则扫描 + 人工抽查 + 确认脱敏后仍可定位故障（补充：见「日志与数据脱敏清单——面向CoAP/Thread的操作与验收」）。（D18-new-008）；在 D18-new-008 中以 `grep -nEi 'password|token|secret|BEGIN .*PRIVATE KEY' pack/*.log` 复验并登记 S8965-5710。对 D18-new-008 的预算口径（S8965-5710）：输入 885 token、输出 445 token、折算 USD 0.000799；伴随 0x9375/93 B/-40 dBm/1 s 的复算参数。

团队复用时把本页的检查清单和模板放入 CoAP 与 Thread/Matter 入网的证据包，并在合并前核对权限、脱敏与成本口径（补充：见「日志与数据脱敏清单——面向CoAP/Thread的操作与验收」）。（记录 S8965-5710/3） 本页算例/预算口径：种子 8965 示例：帧长 93 B、CRC16=0x9375、RSSI -40 dBm、退避 1 s、输入约 885 token/输出约 445 token（示例单价折算 USD 0.000799）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S8965-5710/4）

对 D18-new-008 而言，CoAP 固定报头 4 字节：Ver(2 bit)=01、Type(2 bit)、TKL(4 bit)、Code(8 bit)、Message ID(16 bit)，随后是 0–8 字节 Token 与选项。（D18-new-008），这是后续判定与回归的依据（S8965-5710）。另一条可核验信息：CoAP 选项 delta 编码：nibble 0–12 直接表示，13 表示后跟 1 字节加 13，14 表示后跟 2 字节加 269，15 为保留值（报文格式错误）。（D18-new-008）；它决定 CoAP 与 Thread/Matter 入网的排错顺序与回退点（D18-new-008 / S8965-5710）（补充：见「日志与数据脱敏清单——面向CoAP/Thread的操作与验收」）。对 D18-new-008 的验收而言，日志/抓包/上下文包提交前脱敏检查清单：本页采用 CoAP 与 Thread/Matter 入网作为落地对象，示例值均标注条件（D18-new-008）；核对通过后登记 S8965-5710。记录 D18-new-008/S8965-5710 的示例参数：93 B 帧、0x9375 校验、-40 dBm、1 s 退避、885/445 token（USD 0.000799）。

D18-new-008 记录的对象为 CoAP 与 Thread/Matter 入网，主验证命令 `grep -nEi 'password|token|secret|BEGIN .*PRIVATE KEY' pack/*.log`；本文用日志与数据脱敏清单组织事实、操作与反例，种子 8965 示例：帧长 93 B、CRC16=0x9375、RSSI -40 dBm、退避 1 s、输入约 885 token/输出约 445 token（示例单价折算 USD 0.000799）。（记录 S8965-5710/5） 本页 S8965-5710 复算样例：0x9375（CRC16）、93 B 载荷、-40 dBm、1 s、885/445 token、USD 0.000799，记录于 D18-new-008。验收以「正则扫描 0 命中」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径。（记录 S8965-5710/6）

现场核对项（D18-new-008）：CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留，同时保留 S8965-5710 的原始输出。从风险控制角度，CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进 5 MHz；在 D18-new-008 中把它写成失败注入或回归用例（S8965-5710）。把以下内容写入 D18-new-008 的复现记录：典型故障现象：ot-ctl state 一直是 detached（S8965-5710）。

## 交付要点（8 条）（D18-new-008）

1. **范围与完成定义。** 处理「日志与数据脱敏清单——面向CoAP/Thread的操作与验收」时先固定完成定义：以 `grep -nEi 'password|token|secret|BEGIN .*PRIVATE KEY' pack/*.log` 复跑并满足「正则扫描 0 命中」，改动范围限定在 CoAP 与 Thread/Matter 入网，不顺手修改无关模块。记录 D18-new-008：对象 CoAP 与 Thread/Matter 入网，方法日志与数据脱敏清单，验收命令 `grep -nEi 'password|token|secret|BEGIN .*PRIVATE KEY' pack/*.log`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 RFC 7252 CoAP，噪声日志先裁剪并保留行号。本页输入标识 checklist-log-redaction，来源锚点 RFC 7252 CoAP，算例/预算种子 8965 示例：帧长 93 B、CRC16=0x9375、RSSI -40 dBm、退避 1 s、输入约 885 token/输出约 445 token（示例单价折算 USD 0.000799）。
3. **事实参数与口径。** 引用官方来源 RFC 7252 CoAP 时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D18-new-008：CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…；寄存器/字段 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `grep -nEi 'password|token|secret|BEGIN .*PRIVATE KEY' pack/*.log` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D18-new-008：先执行 `grep -nEi 'password|token|secret|BEGIN .*PRIVATE KEY' pack/*.log` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D18-new-008）：正则扫描 0 命中；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：只脱敏日志不脱敏 pcap；次级风险：替换不完整保留前后缀。两者都应写成反例/失败注入并加入回归集。反例记录（D18-new-008）：只脱敏日志不脱敏 pcap；次级风险替换不完整保留前后缀。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D18-new-008）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `grep -nEi 'password|token|secret|BEGIN .*PRIVATE KEY' pack/*.log` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D18-new-008）：下次重跑 `grep -nEi 'password|token|secret|BEGIN .*PRIVATE KEY' pack/*.log`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D18-new-008）

以下命令按 CoAP 与 Thread/Matter 入网与日志与数据脱敏清单的路径改写后执行，输出与版本需保存到证据目录（记录 D18-new-008）。

```bash
grep -nEi 'password|token|secret|BEGIN .*PRIVATE KEY' pack/*.log
tshark -r cap.pcap -Y 'http.authorization || mqtt.msgtype == 1' -V | head -30
python3 tools/redact_check.py pack/
ot-ctl state
ot-ctl dataset active -x
# 证据保存与校验：种子 8965 示例：帧长 93 B、CRC16=0x9375、RSSI -40 dBm、退避 1 s、输入约 885 token/输出约 445 token（示例单价折算 USD 0.000799）
sha256sum evidence_D18-new-008.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D18-new-008）

```json
{
  "topic": "checklist-log-redaction",
  "domain": "coap-thread",
  "steps": [
    "运行脱敏脚本扫描。",
    "人工抽查关键行/帧。"
  ],
  "checks": [
    "正则扫描 0 命中",
    "pcap 抽检 0 命中",
    "保留行号映射"
  ],
  "source": "RFC 7252 CoAP",
  "verified_at": "2026-12-16"
}
```

## 检查维度对照（D18-new-008）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「日志与数据脱敏清单——面向CoAP…」核对：节点 detached | 网络密钥/PAN ID/信道与网络不一致或距离过远 | ot-ctl dataset active -x + 对比 leader | dataset 六元组一致且 child table 可见节点 |
| 检查维度 2 | 「日志与数据脱敏清单——面向CoAP…」核对：CoAP 超时 | Message ID/Token 未匹配或 UDP 端口被过滤 | 抓包 5683 + netstat | CON 报文收到同 MID 的 ACK |
| 检查维度 3 | 「日志与数据脱敏清单——面向CoAP…」核对：CoAP 4.04 | Uri-Path 选项分段与资源注册不一致 | 抓取请求字节 + 服务端路由表 | 各 Uri-Path 段按顺序拼接后匹配资源 |
| 检查维度 4 | 「日志与数据脱敏清单——面向CoAP…」核对：正则扫描 0 命中 | 是否满足「正则扫描 0 命中」 | 命令 `grep -nEi 'password\|token\|secret\|BEGIN… | 通过 / 需复核（D18-new-008） |
| 检查维度 5 | 「日志与数据脱敏清单——面向CoAP…」核对：pcap 抽检 0 命中 | 是否满足「pcap 抽检 0 命中」 | 命令 `grep -nEi 'password\|token\|secret\|BEGIN… | 通过 / 需复核（D18-new-008） |

## token/重试预算表（D18-new-008）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 885 token / 输出约 445 token | 按示例单价折算 USD 0.000799；种子 8965 示例：帧长 93 B、CRC16=0x9375、RSSI -40 dBm、退避 1 s、输入约 885 token/输出约 445 token（示例单价折算 USD 0.000799） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -40 dBm，帧长 93 B，CRC16=0x9375 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D18-new-008 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D18-new-008）

- **误区 1：** 把「只脱敏日志不脱敏 pcap」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D18-new-008）。纠正：替换不完整保留前后缀（记录 D18-new-008）。
- **误区 2：** 未核对版本与来源就引用参数：RFC 7252 CoAP 的适用版本/章节需与 CoAP 与 Thread/Matter 入网匹配（D18-new-008）。纠正：脱敏后无法定位行号（记录 D18-new-008）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖替换不完整保留前后缀，必须保留失败输出与 diff（D18-new-008）。纠正：无脱敏记录（记录 D18-new-008）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8965 示例：帧长 93 B、CRC16=0x9375、RSSI -40 dBm、退避 1 s、输入约 885 token/输出约 445 token（示例单价折算 USD 0.000799） 仅作口径说明，上板需仪器与环境记录（D18-new-008）。纠正：Thread 数据集（信道/PAN ID/网络密钥）不一致（记录 D18-new-008）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D18-new-008）。纠正：CoAP 选项 delta 编码错误导致解析失败（记录 D18-new-008）。

## 验收核对表（D18-new-008）

- [ ] 正则扫描 0 命中（D18-new-008）
- [ ] pcap 抽检 0 命中（D18-new-008）
- [ ] 保留行号映射（D18-new-008）
- [ ] 记录完整（D18-new-008）
- [ ] 节点 60 s 内 attach 成功且 state=child/router（D18-new-008）
- [ ] CoAP GET 在 2 s 内收到 2.05（D18-new-008）
- [ ] 已保存 `grep -nEi 'password|token|secret|BEGIN .*PRIVATE KEY' pack/*.log` 的原始输出、退出码与版本/日期…（D18-new-008）
- [ ] 已核对 RFC 7252 CoAP 的适用版本/章节并标注来源（D18-new-008）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D18-new-008）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D18-new-008）

## 关联阅读（D18-new-008）

- 配套深化页：[r05-deepen-008-checklist-log-redaction-capture-perm.md](r05-deepen-008-checklist-log-redaction-capture-perm.md)
- 同模块关联：[r05-010-checklist-security-audit.md](r05-010-checklist-security-audit.md)
- 跨模块阅读 D01：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D20）：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)

## 引用来源与核验（D18-new-008）

以下来源用于「日志与数据脱敏清单——面向CoAP/Thread的操作与验收」 口径核对（记录 D18-new-008），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- RFC 7252 CoAP：[https://www.rfc-editor.org/rfc/rfc7252.html](https://www.rfc-editor.org/rfc/rfc7252.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-008）
- ESP-IDF OpenThread 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-008）
- OpenThread CLI 参考：[https://openthread.io/reference/cli/index](https://openthread.io/reference/cli/index)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-008）
- OpenThread Thread 入门：[https://openthread.io/guides/thread-primer](https://openthread.io/guides/thread-primer)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-008）
- CSA Matter 概览：[https://csa-iot.org/all-solutions/matter/](https://csa-iot.org/all-solutions/matter/)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-008）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-008）

---

**上一篇**：[Wi-Fi STA/AP 配网与断连场景下的以太网链路验收清单](./r05-007-checklist-eth-link.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：错误码排错清单（抓包分析）](./r05-009-checklist-error-triage.md)
