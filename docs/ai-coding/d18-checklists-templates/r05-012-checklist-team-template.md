---
title: "CoAP 与 Thread/Matter 入网场景下的团队模板与版本维护清单"
description: "模板库新增/修订/淘汰的检查清单与流程；结合 CoAP 与 Thread/Matter 入网（ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840…（核验日期 2026-12-16）。"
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

# CoAP 与 Thread/Matter 入网场景下的团队模板与版本维护清单

「CoAP 与 Thread/Matter 入网场景下的团队模板与版本维护清单」不假设读者已记住手册细节，因此把对象「CoAP 与 Thread/Matter 入网」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D18-new-012）。本页按团队模板与版本维护清单组织：验收命令为 `python3 tools/template_check.py templates/`，通过标准为「模板字段齐全」，核验日期 2026-12-16；算例口径种子 9353 示例：帧长 121 B、CRC16=0x03B9、RSSI -43 dBm、退避 8 s、输入约 1273 token/输出约 353 token（示例单价折算 USD 0.000806）。

## 事实与参数锚点：CoAP 与 Thread/Matter…（D18-new-012）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | CoAP 与 Thread/Matter 入网 · 记录 D18-new-012 |
| 主题焦点 | 模板库新增/修订/淘汰的检查清单与流程；结合 CoAP 与 Thread/Matter 入网（ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4)… · 记录 D18-new-012 |
| 关键参数/锚点 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta… · 记录 D18-new-012 |
| 寄存器/环境/约束 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… · 记录 D18-new-012 |
| 主验证命令 | `python3 tools/template_check.py templates/` · 记录 D18-new-012 |
| 验收指标 | 模板字段齐全 · 记录 D18-new-012 |
| 适用版本/核验日期 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840…；核验日期：2026-12-16 · 记录 D18-new-012 |

## 现场速查卡：CoAP 与 Thread/Matter…（D18-new-012）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840 (Thread+BLE) / nRF52833 | 页面对象 CoAP/Thread（D18-new-012） |
| 关键参数与范围 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进… | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 2.4 GHz 天线匹配、32 MHz 晶振、Thread Border Router 以太网/Wi-Fi 回程、nRF52840 USB CDC 日志 | 按板级设计与数据手册检查 |
| 常用命令 | ot-ctl state ; ot-ctl dataset active -x ; ot-ctl ifconfig up && ot-ctl thread start | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (2330) openthread: State: detached -> child ; I (5001) ot: radio: channel=15 panid=0x1a2b ; W (8000) coap: retransmission #4 timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | OpenThread CLI 节点 + ot-br-posix border router + Wireshark（802.15.4 抓包） + Python aiocoap 客户端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 9353 示例：帧长 121 B、CRC16=0x03B9、RSSI -43 dBm、退避 8 s、输入约 1273 token/输出约 353 token（示例单价折算 USD 0.000806） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | rfc7252；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D18-new-012 的版本、链接与复查周期 |

## 本页事实清单（D18-new-012）

- **事实 1：** 新增模板需含目的、适用范围、变量、正反例、版本/日期/负责人与评估结果。（D18-new-012）
- **事实 2：** 修订需评审与回归样例验证，记录变更原因。（D18-new-012）
- **事实 3：** 半年复查过期模板（工具版本/价格/命令），淘汰时标注替代项。（D18-new-012）
- **事实 4：** 模板使用率/失败率纳入季度评估。（D18-new-012）
- **事实 5：** CoAP 固定报头 4 字节：Ver(2 bit)=01、Type(2 bit)、TKL(4 bit)、Code(8 bit)、Message ID(16 bit)，随后是 0–8 字节 Token 与选项。（D18-new-012）
- **事实 6：** CoAP GET 的 Code 为 0.01（0x01），2.05 Content 为 0x45，4.04 Not Found 为 0x84；Code 采用 3 位 class + 5 位 detail。（D18-new-012）
- **事实 7：** CoAP 选项 delta 编码：nibble 0–12 直接表示，13 表示后跟 1 字节加 13，14 表示后跟 2 字节加 269，15 为保留值（报文格式错误）。（D18-new-012）
- **事实 8：** CoAP Uri-Path 选项号为 11 且每个路径段一个选项，Content-Format 为 12，Uri-Query 为 15，Block2 为 23，Block1 为 27。（D18-new-012）
- **事实 9：** 模板库新增/修订/淘汰的检查清单与流程：本页采用 CoAP 与 Thread/Matter 入网作为落地对象，示例值均标注条件（D18-new-012）
- **事实 10：** 种子 9353 示例：帧长 121 B、CRC16=0x03B9、RSSI -43 dBm、退避 8 s、输入约 1273 token/输出约 353 token（示例单价折算 USD 0.000806）（D18-new-012）

## 场景拆解与工程边界：CoAP 与 Thread/Matter…（D18-new-012）

D18-new-012 把「CoAP 与 Thread/Matter 入网场景下的团队模板与版本维护清单」当作可验证工程：对象 CoAP 与 Thread/Matter 入网，方法团队模板与版本维护清单，预算口径种子 9353 示例：帧长 121 B、CRC16=0x03B9、RSSI -43 dBm、退避 8 s、输入约 1273 token/输出约 353 token（示例单价折算 USD 0.000806）。（记录 S9353-5953/1） 每条结论都对应 RFC 7252 CoAP 的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D18-new-012）。（记录 S9353-5953/2）

对 D18-new-012 的验收而言，模板库新增/修订/淘汰的检查清单与流程：本页采用 CoAP 与 Thread/Matter 入网作为落地对象，示例值均标注条件（D18-new-012）；核对通过后登记 S9353-5953。现场核对项（D18-new-012）：CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留，同时保留 S9353-5953 的原始输出。把以下内容写入 D18-new-012 的复现记录：CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进 5 MHz（S9353-5953）。

另一条可核验信息：OpenThread CLI 节点 + ot-br-posix border router + Wireshark（802.15.4 抓包） + Python aiocoap 客户端；它决定 CoAP 与 Thread/Matter 入网的排错顺序与回退点（D18-new-012 / S9353-5953）（补充：见「CoAP 与 Thread/Matter 入网场景下的团队模板与版本维护清单」）。在 CoAP 与 Thread/Matter 入网任务里，典型故障现象：CoAP 4.04 或超时无响应，随后用 D18-new-012/S9353-5953 的记录对照预期。示例值核对行（D18-new-012 / S9353-5953）：121 B、CRC16=0x03B9、-43 dBm、退避 8 s、token 1273/353、费用 USD 0.000806。

证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 RFC 7252 CoAP 的版本与访问日期（补充：见「CoAP 与 Thread/Matter 入网场景下的团队模板与版本维护清单」）。（记录 S9353-5953/3） 记录 D18-new-012 的下一步：按 `python3 tools/template_check.py templates/` 复跑并保存输出；若仍失败，把模板无版本/负责人写成最小反例。（记录 S9353-5953/4）

检查 D18-new-012 时不要漏掉：日志样例：I (2330) openthread: State: detached -> child；把它对应到编号 S9353-5953 的命令输出。结合团队模板与版本维护清单，日志样例：W (8000) coap: retransmission #4 timeout；若与预期不符，按 S9353-5953 回到原始证据定位（D18-new-012）。对 D18-new-012 而言，新增模板需含目的、适用范围、变量、正反例、版本/日期/负责人与评估结果。（D18-new-012），这是后续判定与回归的依据（S9353-5953）。记录 D18-new-012/S9353-5953 的示例参数：121 B 帧、0x03B9 校验、-43 dBm、8 s 退避、1273/353 token（USD 0.000806）。

把「CoAP 与 Thread/Matter 入网场景下的团队模板与版本维护清单」当作一次可复跑的小工程（D18-new-012）：对象 CoAP 与 Thread/Matter 入网，关键约束 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…，并用团队模板与版本维护清单固定变量。（记录 S9353-5953/5） 示例值核对行（D18-new-012 / S9353-5953）：121 B、CRC16=0x03B9、-43 dBm、退避 8 s、token 1273/353、费用 USD 0.000806。关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写（补充：见「CoAP 与 Thread/Matter 入网场景下的团队模板与版本维护清单」）。（记录 S9353-5953/6）

围绕 D18-new-012，半年复查过期模板（工具版本/价格/命令），淘汰时标注替代项。（D18-new-012）；该条对应记录编号 S9353-5953。针对团队模板与版本维护清单的落地：CoAP 固定报头 4 字节：Ver(2 bit)=01、Type(2 bit)、TKL(4 bit)、Code(8 bit)、Message ID(16 bit)，随后是 0–8 字节 Token 与选项。（D18-new-012）；把 D18-new-012 的判定结果写入 S9353-5953。现场记录要点：CoAP 选项 delta 编码：nibble 0–12 直接表示，13 表示后跟 1 字节加 13，14 表示后跟 2 字节加 269，15 为保留值（报文格式错误）。（D18-new-012）；填写时附上 D18-new-012 与编号 S9353-5953。

## 方法要点（8 条）（D18-new-012）

1. **范围与完成定义。** 处理「CoAP 与 Thread/Matter 入网场景下的团队模板与版本维护清单」时先固定完成定义：以 `python3 tools/template_check.py templates/` 复跑并满足「模板字段齐全」，改动范围限定在 CoAP 与 Thread/Matter 入网，不顺手修改无关模块。记录 D18-new-012：对象 CoAP 与 Thread/Matter 入网，方法团队模板与版本维护清单，验收命令 `python3 tools/template_check.py templates/`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 RFC 7252 CoAP，噪声日志先裁剪并保留行号。本页输入标识 checklist-team-template，来源锚点 RFC 7252 CoAP，算例/预算种子 9353 示例：帧长 121 B、CRC16=0x03B9、RSSI -43 dBm、退避 8 s、输入约 1273 token/输出约 353 token（示例单价折算 USD 0.000806）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 9353 示例：帧长 121 B、CRC16=0x03B9、RSSI -43 dBm、退避 8 s、输入约 1273 token/输出约 353 token（示例单价折算 USD 0.000806） 仅用于说明计算口径。核验口径 D18-new-012：CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…；寄存器/字段 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D18-new-012：先执行 `python3 tools/template_check.py templates/` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D18-new-012）：模板字段齐全；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D18-new-012）：模板无版本/负责人；次级风险示例含密钥/个人路径。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D18-new-012）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D18-new-012）：下次重跑 `python3 tools/template_check.py templates/`，更新来源日期与遗留项清单。

## 可执行示例与模板（D18-new-012）

以下命令按 CoAP 与 Thread/Matter 入网与团队模板与版本维护清单的路径改写后执行，输出与版本需保存到证据目录（记录 D18-new-012）。

```bash
python3 tools/template_check.py templates/
grep -rn '{{' templates/ | head -20
python3 tools/template_usage.py --quarter 2026Q4
ot-ctl state
ot-ctl dataset active -x
# 证据保存与校验：种子 9353 示例：帧长 121 B、CRC16=0x03B9、RSSI -43 dBm、退避 8 s、输入约 1273 token/输出约 353 token（示例单价折算 USD 0.000806）
sha256sum evidence_D18-new-012.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D18-new-012）

```json
{
  "topic": "checklist-team-template",
  "domain": "coap-thread",
  "steps": [
    "提交模板草案与示例。",
    "评审并跑样例验证。"
  ],
  "checks": [
    "模板字段齐全",
    "正反例通过",
    "版本/复查日期登记"
  ],
  "source": "RFC 7252 CoAP",
  "verified_at": "2026-12-16"
}
```

## 记录与判定表（D18-new-012）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「CoAP 与 Thread/Matter…」核对：节点 detached | 网络密钥/PAN ID/信道与网络不一致或距离过远 | ot-ctl dataset active -x + 对比 leader | dataset 六元组一致且 child table 可见节点 |
| 检查维度 2 | 「CoAP 与 Thread/Matter…」核对：CoAP 超时 | Message ID/Token 未匹配或 UDP 端口被过滤 | 抓包 5683 + netstat | CON 报文收到同 MID 的 ACK |
| 检查维度 3 | 「CoAP 与 Thread/Matter…」核对：CoAP 4.04 | Uri-Path 选项分段与资源注册不一致 | 抓取请求字节 + 服务端路由表 | 各 Uri-Path 段按顺序拼接后匹配资源 |
| 检查维度 4 | 「CoAP 与 Thread/Matter…」核对：模板字段齐全 | 是否满足「模板字段齐全」 | 命令 `python3 tools/template_check.py templates/`… | 通过 / 需复核（D18-new-012） |
| 检查维度 5 | 「CoAP 与 Thread/Matter…」核对：正反例通过 | 是否满足「正反例通过」 | 命令 `python3 tools/template_check.py templates/`… | 通过 / 需复核（D18-new-012） |

## 资源与成本口径（D18-new-012）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1273 token / 输出约 353 token | 按示例单价折算 USD 0.000806；种子 9353 示例：帧长 121 B、CRC16=0x03B9、RSSI -43 dBm、退避 8 s、输入约 1273 token/输出约 353 token（示例单价折算 USD 0.000806） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -43 dBm，帧长 121 B，CRC16=0x03B9 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D18-new-012 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D18-new-012）

- **误区 1：** 把「模板无版本/负责人」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D18-new-012）。纠正：示例含密钥/个人路径（记录 D18-new-012）。
- **误区 2：** 未核对版本与来源就引用参数：RFC 7252 CoAP 的适用版本/章节需与 CoAP 与 Thread/Matter 入网匹配（D18-new-012）。纠正：长期不复查（记录 D18-new-012）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖示例含密钥/个人路径，必须保留失败输出与 diff（D18-new-012）。纠正：低效模板不淘汰（记录 D18-new-012）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 9353 示例：帧长 121 B、CRC16=0x03B9、RSSI -43 dBm、退避 8 s、输入约 1273 token/输出约 353 token（示例单价折算 USD 0.000806） 仅作口径说明，上板需仪器与环境记录（D18-new-012）。纠正：Thread 数据集（信道/PAN ID/网络密钥）不一致（记录 D18-new-012）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D18-new-012）。纠正：CoAP 选项 delta 编码错误导致解析失败（记录 D18-new-012）。

## 核对清单（D18-new-012）

- [ ] 模板字段齐全（D18-new-012）
- [ ] 正反例通过（D18-new-012）
- [ ] 版本/复查日期登记（D18-new-012）
- [ ] 季度清理记录（D18-new-012）
- [ ] 节点 60 s 内 attach 成功且 state=child/router（D18-new-012）
- [ ] CoAP GET 在 2 s 内收到 2.05（D18-new-012）
- [ ] 已保存 `python3 tools/template_check.py templates/` 的原始输出、退出码与版本/日期（2026-12-16）（D18-new-012）
- [ ] 已核对 RFC 7252 CoAP 的适用版本/章节并标注来源（D18-new-012）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D18-new-012）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D18-new-012）

## 关联阅读（D18-new-012）

- 同模块关联：[r05-010-checklist-security-audit.md](r05-010-checklist-security-audit.md)
- 跨模块阅读 D01：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D20）：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)

## 来源与口径核对（D18-new-012）

以下来源用于「CoAP 与 Thread/Matter…」 口径核对（记录 D18-new-012），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「CoAP 与 Thread/Matter 入网场景下的团队模板与版本维护清单」）。

- RFC 7252 CoAP：[https://www.rfc-editor.org/rfc/rfc7252.html](https://www.rfc-editor.org/rfc/rfc7252.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-012）
- ESP-IDF OpenThread 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-012）
- OpenThread CLI 参考：[https://openthread.io/reference/cli/index](https://openthread.io/reference/cli/index)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-012）
- OpenThread Thread 入门：[https://openthread.io/guides/thread-primer](https://openthread.io/guides/thread-primer)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-012）
- CSA Matter 概览：[https://csa-iot.org/all-solutions/matter/](https://csa-iot.org/all-solutions/matter/)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-012）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-012）

---

**上一篇**：[交接与归档清单：Wi-Fi 配网实战](./r05-011-checklist-handoff.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Wi-Fi 配网验收清单：抓包分析实战——版本升级回归](./r05-deepen-001-checklist-wifi-provision-upgrade-regression.md)
