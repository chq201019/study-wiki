---
title: "CoAP/Thread项目测试计划字段与判定表"
description: "为 CoAP 与 Thread/Matter 入网（ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840 (Thread+BLE) / nRF52833）编写测试计划…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "coap-thread", "topic/coap", "topic/thread"]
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

# CoAP/Thread项目测试计划字段与判定表

「CoAP/Thread项目测试计划字段与判定表」不假设读者已记住手册细节，因此把对象「CoAP 与 Thread/Matter 入网」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D03-new-020）。本页按测试计划组织：验收命令为 `ot-ctl state`，通过标准为「测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值（补充：见「CoAP/Thread项目测试计划字段与判定表」）。」，核验日期 2026-12-16；算例口径种子 4967 示例：帧长 55 B、CRC16=0x1937、RSSI -57 dBm、退避 4 s、输入约 1087 token/输出约 287 token（示例单价折算 USD 0.00067）。

## 场景事实卡：CoAP/Thread项目测试计划…（D03-new-020）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | CoAP 与 Thread/Matter 入网 · 记录 D03-new-020 |
| 主题焦点 | 为 CoAP 与 Thread/Matter 入网（ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840… · 记录 D03-new-020 |
| 关键参数/锚点 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta… · 记录 D03-new-020 |
| 寄存器/环境/约束 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… · 记录 D03-new-020 |
| 主验证命令 | `ot-ctl state` · 记录 D03-new-020 |
| 验收指标 | 测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。· 记录 D03-new-020 |
| 适用版本/核验日期 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840…；核验日期：2026-12-16 · 记录 D03-new-020 |

## 关键字段与命令速查表：CoAP/Thread项目测试计划…（D03-new-020）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840 (Thread+BLE) / nRF52833 | 页面对象 CoAP/Thread（D03-new-020） |
| 关键参数与范围 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进… | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 2.4 GHz 天线匹配、32 MHz 晶振、Thread Border Router 以太网/Wi-Fi 回程、nRF52840 USB CDC 日志 | 按板级设计与数据手册检查 |
| 常用命令 | ot-ctl state ; ot-ctl dataset active -x ; ot-ctl ifconfig up && ot-ctl thread start | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (2330) openthread: State: detached -> child ; I (5001) ot: radio: channel=15 panid=0x1a2b ; W (8000) coap: retransmission #4 timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | OpenThread CLI 节点 + ot-br-posix border router + Wireshark（802.15.4 抓包） + Python aiocoap 客户端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4967 示例：帧长 55 B、CRC16=0x1937、RSSI -57 dBm、退避 4 s、输入约 1087 token/输出约 287 token（示例单价折算 USD 0.00067） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | rfc7252；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D03-new-020 的版本、链接与复查周期 |

## 事实与参数记录（D03-new-020）

- **事实 1：** 测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。（D03-new-020）
- **事实 2：** 弱网测试用 tc netem 或衰减器设定明确参数：delay 200 ms、loss 5%、duplicate 1%、reorder 10%。（D03-new-020）
- **事实 3：** 网络协议测试需包含抓包断言（如四步握手完整、无 SYN 重传风暴、CoAP ACK 匹配 Message ID）。（D03-new-020）
- **事实 4：** 硬件在环测试记录板卡序列号、固件 commit、烧录方式与供电条件，保证可复现。（D03-new-020）
- **事实 5：** 退出标准：P0/P1 用例 100% 通过、P2 ≥95%、无未关闭阻断缺陷，并附原始日志/抓包。（D03-new-020）
- **事实 6：** CoAP 固定报头 4 字节：Ver(2 bit)=01、Type(2 bit)、TKL(4 bit)、Code(8 bit)、Message ID(16 bit)，随后是 0–8 字节 Token 与选项。（D03-new-020）
- **事实 7：** CoAP GET 的 Code 为 0.01（0x01），2.05 Content 为 0x45，4.04 Not Found 为 0x84；Code 采用 3 位 class + 5 位 detail。（D03-new-020）
- **事实 8：** CoAP 选项 delta 编码：nibble 0–12 直接表示，13 表示后跟 1 字节加 13，14 表示后跟 2 字节加 269，15 为保留值（报文格式错误）。（D03-new-020）
- **事实 9：** CoAP Uri-Path 选项号为 11 且每个路径段一个选项，Content-Format 为 12，Uri-Query 为 15，Block2 为 23，Block1 为 27。（D03-new-020）
- **事实 10：** 种子 4967 示例：帧长 55 B、CRC16=0x1937、RSSI -57 dBm、退避 4 s、输入约 1087 token/输出约 287 token（示例单价折算 USD 0.00067）（D03-new-020）

## 适用场景与风险边界：CoAP/Thread项目测试计划…（D03-new-020）

围绕「CoAP/Thread项目测试计划字段与判定表」（记录 D03-new-020），工程对象是 CoAP 与 Thread/Matter 入网，本轮用测试计划把现象、证据与验收拆成可复跑步骤，种子 4967 示例：帧长 55 B、CRC16=0x1937、RSSI -57 dBm、退避 4 s、输入约 1087 token/输出约 287 token（示例单价折算 USD 0.00067）。（记录 S4967-3682/1） 复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测。（记录 S4967-3682/2）

本页证据要求写明：CoAP 选项 delta 编码：nibble 0–12 直接表示，13 表示后跟 1 字节加 13，14 表示后跟 2 字节加 269，15 为保留值（报文格式错误）。（D03-new-020），并据此记录 S4967-3682。复核清单第 D03-new-020 项：种子 4967 示例：帧长 55 B、CRC16=0x1937、RSSI -57 dBm、退避 4 s、输入约 1087 token/输出约 287 token（示例单价折算 USD 0.00067）（D03-new-020）（编号 S4967-3682）。围绕 D03-new-020，CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11、Content-Format=12、Uri-Query=15、Block2=23、Block1=27；802.15.4 信道 11–26；该条对应记录编号 S4967-3682。

结合测试计划，CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进 5 MHz；若与预期不符，按 S4967-3682 回到原始证据定位（D03-new-020）。执行测试计划时注意：典型故障现象：ot-ctl state 一直是 detached；最终由 D03-new-020 的清单核验（S4967-3682）。编号 S4967-3682（D03-new-020）的算例条件：CRC16=0x1937，帧长 55 B，信号 -57 dBm，重试退避 4 s，预算 1087+287 token（USD 0.00067）。

若日志或抓包与预期不符，先复核 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项… 与版本信息，再调整假设（D03-new-020）（补充：见「CoAP/Thread项目测试计划字段与判定表」）。（记录 S4967-3682/3） 记录 D03-new-020 的下一步：按 `ot-ctl state` 复跑并保存输出；若仍失败，把测试计划缺少可测字段或版本引用写成最小反例。（记录 S4967-3682/4）

现场核对项（D03-new-020）：典型故障现象：节点加入后 1 min 内掉线，同时保留 S4967-3682 的原始输出。针对测试计划的落地：日志样例：I (5001) ot: radio: channel=15 panid=0x1a2b；把 D03-new-020 的判定结果写入 S4967-3682。对 D03-new-020 的验收而言，测试计划缺少可测字段或版本引用；核对通过后登记 S4967-3682。本页 S4967-3682 复算样例：0x1937（CRC16）、55 B 载荷、-57 dBm、4 s、1087/287 token、USD 0.00067，记录于 D03-new-020。

「CoAP/Thread项目测试计划字段与判定表」是 D03-new-020 的核心记录：对象 CoAP 与 Thread/Matter 入网，方法测试计划，所有数值均标注来源/测试条件，种子 4967 示例：帧长 55 B、CRC16=0x1937、RSSI -57 dBm、退避 4 s、输入约 1087 token/输出约 287 token（示例单价折算 USD 0.00067）。（记录 S4967-3682/5） 本页 D03-new-020 的种子算例（S4967-3682）：帧长 55 B、CRC16=0x1937、RSSI -57 dBm、退避 4 s、输入约 1087 token/输出约 287 token（USD 0.00067）。验收以「测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值（补充：见「CoAP/Thread项目测试计划字段与判定表」）。」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径（补充：见「CoAP/Thread项目测试计划字段与判定表」）。（记录 S4967-3682/6）

复核清单第 D03-new-020 项：Thread 数据集（信道/PAN ID/网络密钥）不一致（编号 S4967-3682）。另一条可核验信息：测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值；它决定 CoAP 与 Thread/Matter 入网的排错顺序与回退点（D03-new-020 / S4967-3682）。现场记录要点：网络协议测试需包含抓包断言（如四步握手完整、无 SYN 重传风暴、CoAP ACK 匹配 Message ID）；填写时附上 D03-new-020 与编号 S4967-3682。

## 关键要点（8 条）（D03-new-020）

1. **范围与完成定义。** 处理「CoAP/Thread项目测试计划字段与判定表」时先固定完成定义：以 `ot-ctl state` 复跑并满足「测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。」，改动范围限定在 CoAP 与 Thread/Matter 入网，不顺手修改无关模块。记录 D03-new-020：对象 CoAP 与 Thread/Matter 入网，方法测试计划，验收命令 `ot-ctl state`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 RFC 7252 CoAP，噪声日志先裁剪并保留行号。本页输入标识 coap-thread-testplan，来源锚点 RFC 7252 CoAP，算例/预算种子 4967 示例：帧长 55 B、CRC16=0x1937、RSSI -57 dBm、退避 4 s、输入约 1087 token/输出约 287 token（示例单价折算 USD 0.00067）。
3. **事实参数与口径。** 引用官方来源 RFC 7252 CoAP 时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D03-new-020：CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…；寄存器/字段 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D03-new-020：先执行 `ot-ctl state` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。与异常路径；保留 `ot-ctl state` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D03-new-020）：测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：测试计划缺少可测字段或版本引用；次级风险：规格与测试/接口契约不一致。两者都应写成反例/失败注入并加入回归集。反例记录（D03-new-020）：测试计划缺少可测字段或版本引用；次级风险规格与测试/接口契约不一致。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D03-new-020）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D03-new-020）：下次重跑 `ot-ctl state`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D03-new-020）

以下命令按 CoAP 与 Thread/Matter 入网与测试计划的路径改写后执行，输出与版本需保存到证据目录（记录 D03-new-020）（补充：见「CoAP/Thread项目测试计划字段与判定表」）。

```bash
ot-ctl state
ot-ctl dataset active -x
ot-ctl ifconfig up && ot-ctl thread start
ot-ctl router table && ot-ctl child table
git diff --stat
cat spec.md | sed -n '1,120p'
# 证据保存与校验：种子 4967 示例：帧长 55 B、CRC16=0x1937、RSSI -57 dBm、退避 4 s、输入约 1087 token/输出约 287 token（示例单价折算 USD 0.00067）
sha256sum evidence_D03-new-020.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 测试计划字段模板（D03-new-020）

```yaml
- field: "测试范围与不在范围"
- field: "测试环境/硬件/仪器/版本"
- field: "测试类型（单元/集成/弱网/压力/安全）"
- field: "用例矩阵与优先级"
- field: "通过/退出标准"
- field: "缺陷跟踪与回归策略"
  source: "CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not…"
  acceptance: "节点 60 s 内 attach 成功且 state=child/router"
  status: draft
```

## 核对、判定与证据矩阵（D03-new-020）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「CoAP/Thread项目测试计划字段与判定表」核对：节点 detached | 网络密钥/PAN ID/信道与网络不一致或距离过远 | ot-ctl dataset active -x + 对比 leader | dataset 六元组一致且 child table 可见节点 |
| 检查维度 2 | 「CoAP/Thread项目测试计划字段与判定表」核对：CoAP 超时 | Message ID/Token 未匹配或 UDP 端口被过滤 | 抓包 5683 + netstat | CON 报文收到同 MID 的 ACK |
| 检查维度 3 | 「CoAP/Thread项目测试计划字段与判定表」核对：CoAP 4.04 | Uri-Path 选项分段与资源注册不一致 | 抓取请求字节 + 服务端路由表 | 各 Uri-Path 段按顺序拼接后匹配资源 |
| 检查维度 4 | 「CoAP/Thread项目测试计划字段与判定表」核对：测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈… | 是否满足「测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。」 | 命令 `ot-ctl state` 输出/日志 | 通过 / 需复核（D03-new-020） |
| 检查维度 5 | 「CoAP/Thread项目测试计划字段与判定表」核对：弱网测试用 tc netem 或衰减器设定明确参数：delay… | 是否满足「弱网测试用 tc netem 或衰减器设定明确参数：delay 200 ms、loss… | 命令 `ot-ctl state` 输出/日志 | 通过 / 需复核（D03-new-020） |

## 预算、重试与时间口径（D03-new-020）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1087 token / 输出约 287 token | 按示例单价折算 USD 0.00067；种子 4967 示例：帧长 55 B、CRC16=0x1937、RSSI -57 dBm、退避 4 s、输入约 1087 token/输出约 287 token（示例单价折算 USD 0.00067） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -57 dBm，帧长 55 B，CRC16=0x1937 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D03-new-020 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D03-new-020）

- **误区 1：** 把「测试计划缺少可测字段或版本引用」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D03-new-020）。纠正：规格与测试/接口契约不一致（记录 D03-new-020）。
- **误区 2：** 未核对版本与来源就引用参数：RFC 7252 CoAP 的适用版本/章节需与 CoAP 与 Thread/Matter 入网匹配（D03-new-020）。纠正：Thread 数据集（信道/PAN ID/网络密钥）不一致（记录 D03-new-020）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖规格与测试/接口契约不一致，必须保留失败输出与 diff（D03-new-020）。纠正：CoAP 选项 delta 编码错误导致解析失败（记录 D03-new-020）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4967 示例：帧长 55 B、CRC16=0x1937、RSSI -57 dBm、退避 4 s、输入约 1087 token/输出约 287 token（示例单价折算 USD 0.00067） 仅作口径说明，上板需仪器与环境记录（D03-new-020）。纠正：测试计划缺少可测字段或版本引用（记录 D03-new-020）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D03-new-020）。纠正：规格与测试/接口契约不一致（记录 D03-new-020）。

## 核对清单（D03-new-020）

- [ ] 测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。（D03-new-020）
- [ ] 弱网测试用 tc netem 或衰减器设定明确参数：delay 200 ms、loss 5%、duplicate 1%、reorder 10%。（D03-new-020）
- [ ] 网络协议测试需包含抓包断言（如四步握手完整、无 SYN 重传风暴、CoAP ACK 匹配 Message ID）。（D03-new-020）
- [ ] 硬件在环测试记录板卡序列号、固件 commit、烧录方式与供电条件，保证可复现。（D03-new-020）
- [ ] 退出标准：P0/P1 用例 100% 通过、P2 ≥95%、无未关闭阻断缺陷，并附原始日志/抓包。（D03-new-020）
- [ ] 字段带型号/版本/来源章节（D03-new-020）
- [ ] 已保存 `ot-ctl state` 的原始输出、退出码与版本/日期（2026-12-16）（D03-new-020）
- [ ] 已核对 RFC 7252 CoAP 的适用版本/章节并标注来源（D03-new-020）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D03-new-020）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D03-new-020）

## 关联阅读（D03-new-020）

- 配套深化页：[r05-deepen-020-coap-thread-testplan-mcp-perm.md](r05-deepen-020-coap-thread-testplan-mcp-perm.md)
- 同模块关联：[r05-011-mqtt-tls-prd.md](r05-011-mqtt-tls-prd.md)
- 跨模块阅读 D06：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D05）：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)

## 来源与访问日期（D03-new-020）

以下来源用于「CoAP/Thread项目测试计划字段与判定表」 口径核对（记录 D03-new-020），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- RFC 7252 CoAP：[https://www.rfc-editor.org/rfc/rfc7252.html](https://www.rfc-editor.org/rfc/rfc7252.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-020）
- ESP-IDF OpenThread 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-020）
- OpenThread CLI 参考：[https://openthread.io/reference/cli/index](https://openthread.io/reference/cli/index)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-020）
- OpenThread Thread 入门：[https://openthread.io/guides/thread-primer](https://openthread.io/guides/thread-primer)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-020）
- CSA Matter 概览：[https://csa-iot.org/all-solutions/matter/](https://csa-iot.org/all-solutions/matter/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-020）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-020）

---

**上一篇**：[从需求到证据：CoAP/Thread 验收标准](./r05-019-coap-thread-acceptance.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[LwIP/TCP 协议栈与 Socket 排错产品需求文档 PRD：规格与验收](./r05-021-lwip-tcp-prd.md)
