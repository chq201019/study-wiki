---
title: "CoAP 与 Thread/Matter 入网场景下的Skill：BLE 连接故障分诊"
description: "把 BLE 断连/ATT 错误/广播不可见的排查流程固化为可复用 Skill；结合 CoAP 与 Thread/Matter 入网（ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) /…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d09", "MCP/工具调用/Agent/Skills", "coap-thread", "topic/coap", "topic/thread"]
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

# CoAP 与 Thread/Matter 入网场景下的Skill：BLE 连接故障分诊

「CoAP 与 Thread/Matter 入网场景下的Skill：BLE 连接故障分诊」不假设读者已记住手册细节，因此把对象「CoAP 与 Thread/Matter 入网」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D09-new-007）。本页按 Skill：BLE 连接故障分诊组织：验收命令为 `btmon -w ble.btsnoop`，通过标准为「输入不全时先索要证据」，核验日期 2026-12-16；算例口径种子 9760 示例：帧长 48 B、CRC16=0x7C20、RSSI -65 dBm、退避 1 s、输入约 1680 token/输出约 280 token（示例单价折算 USD 0.00084）。

## 对象、参数与验收锚点：CoAP 与 Thread/Matter…（D09-new-007）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | CoAP 与 Thread/Matter 入网 · 记录 D09-new-007 |
| 主题焦点 | 把 BLE 断连/ATT 错误/广播不可见的排查流程固化为可复用 Skill；结合 CoAP 与 Thread/Matter 入网（ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) /… · 记录 D09-new-007 |
| 关键参数/锚点 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta… · 记录 D09-new-007 |
| 寄存器/环境/约束 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… · 记录 D09-new-007 |
| 主验证命令 | `btmon -w ble.btsnoop` · 记录 D09-new-007 |
| 验收指标 | 输入不全时先索要证据 · 记录 D09-new-007 |
| 适用版本/核验日期 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840…；核验日期：2026-12-16 · 记录 D09-new-007 |

## 现场速查卡：CoAP 与 Thread/Matter…（D09-new-007）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-C6 (Wi-Fi 6+BLE 5+802.15.4) / ESP32-H2 (BLE 5+802.15.4) / nRF52840 (Thread+BLE) / nRF52833 | 页面对象 CoAP/Thread（D09-new-007） |
| 关键参数与范围 | CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项 Uri-Host=3、Observe=6、Uri-Path=11… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进… | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 2.4 GHz 天线匹配、32 MHz 晶振、Thread Border Router 以太网/Wi-Fi 回程、nRF52840 USB CDC 日志 | 按板级设计与数据手册检查 |
| 常用命令 | ot-ctl state ; ot-ctl dataset active -x ; ot-ctl ifconfig up && ot-ctl thread start | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (2330) openthread: State: detached -> child ; I (5001) ot: radio: channel=15 panid=0x1a2b ; W (8000) coap: retransmission #4 timeout | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | OpenThread CLI 节点 + ot-br-posix border router + Wireshark（802.15.4 抓包） + Python aiocoap 客户端 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 9760 示例：帧长 48 B、CRC16=0x7C20、RSSI -65 dBm、退避 1 s、输入约 1680 token/输出约 280 token（示例单价折算 USD 0.00084） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | rfc7252；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D09-new-007 的版本、链接与复查周期 |

## 数据与来源事实（D09-new-007）

- **事实 1：** Skill 输入：现象、芯片/协议栈版本、手机型号、btmon/btsnoop 日志、GATT 表摘要。（D09-new-007）
- **事实 2：** 按连接参数→广播→GATT/CCCD→错误码→功耗/射频顺序输出检查项与证据缺口。（D09-new-007）
- **事实 3：** 每步给出具体命令（btmon、bluetoothctl、nRF Connect）与判定阈值。（D09-new-007）
- **事实 4：** 输出只给结论+证据+下一步，不直接改代码；需人工确认后再生成补丁。（D09-new-007）
- **事实 5：** CoAP 固定报头 4 字节：Ver(2 bit)=01、Type(2 bit)、TKL(4 bit)、Code(8 bit)、Message ID(16 bit)，随后是 0–8 字节 Token 与选项。（D09-new-007）
- **事实 6：** CoAP GET 的 Code 为 0.01（0x01），2.05 Content 为 0x45，4.04 Not Found 为 0x84；Code 采用 3 位 class + 5 位 detail。（D09-new-007）
- **事实 7：** CoAP 选项 delta 编码：nibble 0–12 直接表示，13 表示后跟 1 字节加 13，14 表示后跟 2 字节加 269，15 为保留值（报文格式错误）。（D09-new-007）
- **事实 8：** CoAP Uri-Path 选项号为 11 且每个路径段一个选项，Content-Format 为 12，Uri-Query 为 15，Block2 为 23，Block1 为 27。（D09-new-007）
- **事实 9：** 把 BLE 断连/ATT 错误/广播不可见的排查流程固化为可复用 Skill：本页采用 CoAP 与 Thread/Matter 入网作为落地对象，示例值均标注条件（D09-new-007）
- **事实 10：** 种子 9760 示例：帧长 48 B、CRC16=0x7C20、RSSI -65 dBm、退避 1 s、输入约 1680 token/输出约 280 token（示例单价折算 USD 0.00084）（D09-new-007）

## 工程场景与边界条件：CoAP 与 Thread/Matter…（D09-new-007）

本页 D09-new-007 处理「CoAP 与 Thread/Matter 入网场景下的Skill：BLE 连接故障分诊」，对象锁定为 CoAP 与 Thread/Matter 入网，方法以 Skill：BLE 连接故障分诊为主线，先固定种子 9760 示例：帧长 48 B、CRC16=0x7C20、RSSI -65 dBm、退避 1 s、输入约 1680 token/输出约 280 token（示例单价折算 USD 0.00084）。（记录 S9760-5104/1） 如果 RFC 7252 CoAP 的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S9760-5104/2）

复核清单第 D09-new-007 项：CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta/length nibble：0–12 直接、13(+13 1B)、14(+269 2B)、15 保留（编号 S9760-5104）。围绕 D09-new-007，CoAP ACK_TIMEOUT 2 s、ACK_RANDOM_FACTOR 1.5、MAX_RETRANSMIT 4、EXCHANGE_LIFETIME 247 s；Thread 802.15.4 250 kbps，信道 11=2405 MHz 到 26=2480 MHz 步进 5 MHz；该条对应记录编号 S9760-5104。围绕 D09-new-007，典型故障现象：ot-ctl state 一直是 detached；该条对应记录编号 S9760-5104。

在 CoAP 与 Thread/Matter 入网任务里，典型故障现象：CoAP 4.04 或超时无响应，随后用 D09-new-007/S9760-5104 的记录对照预期。从 CoAP 与 Thread/Matter 入网的观测点出发，日志样例：I (2330) openthread: State: detached -> child；D09-new-007 的复跑结果记入 S9760-5104。示例值核对行（D09-new-007 / S9760-5104）：48 B、CRC16=0x7C20、-65 dBm、退避 1 s、token 1680/280、费用 USD 0.00084。

把正常与异常现象都转为可判定条目，并保存到 CoAP 与 Thread/Matter 入网的证据目录；参数 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…（补充：见「CoAP 与 Thread/Matter 入网场景下的Skill：BLE 连接故障分诊」）。（记录 S9760-5104/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S9760-5104/4）

本页证据要求写明：日志样例：W (8000) coap: retransmission #4 timeout，并据此记录 S9760-5104。在 CoAP 与 Thread/Matter 入网任务里，分诊结论可追溯到日志/btsnoop，随后用 D09-new-007/S9760-5104 的记录对照预期。对 D09-new-007 的验收而言，编写分诊决策表与命令片段；核对通过后登记 S9760-5104。记录 D09-new-007/S9760-5104 的示例参数：48 B 帧、0x7C20 校验、-65 dBm、1 s 退避、1680/280 token（USD 0.00084）。

围绕「CoAP 与 Thread/Matter 入网场景下的Skill：BLE 连接故障分诊」（记录 D09-new-007），工程对象是 CoAP 与 Thread/Matter 入网，本轮用 Skill：BLE 连接故障分诊把现象、证据与验收拆成可复跑步骤，种子 9760 示例：帧长 48 B、CRC16=0x7C20、RSSI -65 dBm、退避 1 s、输入约 1680 token/输出约 280 token（示例单价折算 USD 0.00084）。（记录 S9760-5104/5） 本页 S9760-5104 复算样例：0x7C20（CRC16）、48 B 载荷、-65 dBm、1 s、1680/280 token、USD 0.00084，记录于 D09-new-007。复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「CoAP 与 Thread/Matter 入网场景下的Skill：BLE 连接故障分诊」）。（记录 S9760-5104/6）

现场核对项（D09-new-007）：Skill 输入：现象、芯片/协议栈版本、手机型号、btmon/btsnoop 日志、GATT 表摘要。（D09-new-007），同时保留 S9760-5104 的原始输出。另一条可核验信息：每步给出具体命令（btmon、bluetoothctl、nRF Connect）与判定阈值。（D09-new-007）；它决定 CoAP 与 Thread/Matter 入网的排错顺序与回退点（D09-new-007 / S9760-5104）（补充：见「CoAP 与 Thread/Matter 入网场景下的Skill：BLE 连接故障分诊」）。将 CoAP 固定报头 4 字节：Ver(2 bit)=01、Type(2 bit)、TKL(4 bit)、Code(8 bit)、Message ID(16 bit)，随后是 0–8 字节 Token 与选项。（D09-new-007） 列为 D09-new-007 的必填证据（编号 S9760-5104）。

## 交付要点（8 条）（D09-new-007）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `btmon -w ble.btsnoop` 的退出码/摘要，再决定是否修改配置或代码。记录 D09-new-007：对象 CoAP 与 Thread/Matter 入网，方法 Skill：BLE 连接故障分诊，验收命令 `btmon -w ble.btsnoop`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 skill-ble-triage，来源锚点 RFC 7252 CoAP，算例/预算种子 9760 示例：帧长 48 B、CRC16=0x7C20、RSSI -65 dBm、退避 1 s、输入约 1680 token/输出约 280 token（示例单价折算 USD 0.00084）。
3. **事实参数与口径。** 参数与寄存器以 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项… 为准，写清单位、位宽与条件（如 CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…）；涉及写 1 清除/只读位需回读确认。核验口径 D09-new-007：CoAP 默认 UDP 5683、DTLS 5684；4 字节固定报头：Ver=01、Type(2)、TKL(4) 0–8、Code(8)、Message ID(16)、Token(0–8)；选项 delta…；寄存器/字段 CoAP Code：GET 0.01=0x01、2.05 Content=0x45、4.04 Not Found=0x84、4.05 Method Not Allowed=0x85、5.03 Service Unavailable=0xA3；选项…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `btmon -w ble.btsnoop` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D09-new-007：先执行 `btmon -w ble.btsnoop` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D09-new-007）：输入不全时先索要证据；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D09-new-007）：把连接参数问题误判为射频问题；次级风险缺日志仍给确定性结论。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D09-new-007）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `btmon -w ble.btsnoop` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D09-new-007）：下次重跑 `btmon -w ble.btsnoop`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D09-new-007）

以下命令按 CoAP 与 Thread/Matter 入网与 Skill：BLE 连接故障分诊的路径改写后执行，输出与版本需保存到证据目录（记录 D09-new-007）。

```bash
btmon -w ble.btsnoop
bluetoothctl  # info / gatt.list-attributes
tshark -r ble.pcapng -Y 'btatt.opcode == 0x12'
ot-ctl state
ot-ctl dataset active -x
# 证据保存与校验：种子 9760 示例：帧长 48 B、CRC16=0x7C20、RSSI -65 dBm、退避 1 s、输入约 1680 token/输出约 280 token（示例单价折算 USD 0.00084）
sha256sum evidence_D09-new-007.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D09-new-007）

```json
{
  "topic": "skill-ble-triage",
  "domain": "coap-thread",
  "steps": [
    "定义 Skill 触发条件与输入清单。",
    "编写分诊决策表与命令片段。"
  ],
  "checks": [
    "输入不全时先索要证据",
    "分诊结论可追溯到日志/btsnoop",
    "修复建议含验收条件"
  ],
  "source": "RFC 7252 CoAP",
  "verified_at": "2026-12-16"
}
```

## 检查维度对照（D09-new-007）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「CoAP 与 Thread/Matter…」核对：节点 detached | 网络密钥/PAN ID/信道与网络不一致或距离过远 | ot-ctl dataset active -x + 对比 leader | dataset 六元组一致且 child table 可见节点 |
| 检查维度 2 | 「CoAP 与 Thread/Matter…」核对：CoAP 超时 | Message ID/Token 未匹配或 UDP 端口被过滤 | 抓包 5683 + netstat | CON 报文收到同 MID 的 ACK |
| 检查维度 3 | 「CoAP 与 Thread/Matter…」核对：CoAP 4.04 | Uri-Path 选项分段与资源注册不一致 | 抓取请求字节 + 服务端路由表 | 各 Uri-Path 段按顺序拼接后匹配资源 |
| 检查维度 4 | 「CoAP 与 Thread/Matter…」核对：输入不全时先索要证据 | 是否满足「输入不全时先索要证据」 | 命令 `btmon -w ble.btsnoop` 输出/日志 | 通过 / 需复核（D09-new-007） |
| 检查维度 5 | 「CoAP 与 Thread/Matter…」核对：分诊结论可追溯到日志/btsnoop | 是否满足「分诊结论可追溯到日志/btsnoop」 | 命令 `btmon -w ble.btsnoop` 输出/日志 | 通过 / 需复核（D09-new-007） |

## token/重试预算表（D09-new-007）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1680 token / 输出约 280 token | 按示例单价折算 USD 0.00084；种子 9760 示例：帧长 48 B、CRC16=0x7C20、RSSI -65 dBm、退避 1 s、输入约 1680 token/输出约 280 token（示例单价折算 USD 0.00084） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -65 dBm，帧长 48 B，CRC16=0x7C20 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D09-new-007 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D09-new-007）

- **误区 1：** 把「把连接参数问题误判为射频问题」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D09-new-007）。纠正：缺日志仍给确定性结论（记录 D09-new-007）。
- **误区 2：** 未核对版本与来源就引用参数：RFC 7252 CoAP 的适用版本/章节需与 CoAP 与 Thread/Matter 入网匹配（D09-new-007）。纠正：建议关闭加密/校验（记录 D09-new-007）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖缺日志仍给确定性结论，必须保留失败输出与 diff（D09-new-007）。纠正：输出过长淹没关键步骤（记录 D09-new-007）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 9760 示例：帧长 48 B、CRC16=0x7C20、RSSI -65 dBm、退避 1 s、输入约 1680 token/输出约 280 token（示例单价折算 USD 0.00084） 仅作口径说明，上板需仪器与环境记录（D09-new-007）。纠正：Thread 数据集（信道/PAN ID/网络密钥）不一致（记录 D09-new-007）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D09-new-007）。纠正：CoAP 选项 delta 编码错误导致解析失败（记录 D09-new-007）。

## 放行检查（D09-new-007）

- [ ] 输入不全时先索要证据（D09-new-007）
- [ ] 分诊结论可追溯到日志/btsnoop（D09-new-007）
- [ ] 修复建议含验收条件（D09-new-007）
- [ ] 已知案例回放命中（D09-new-007）
- [ ] 节点 60 s 内 attach 成功且 state=child/router（D09-new-007）
- [ ] CoAP GET 在 2 s 内收到 2.05（D09-new-007）
- [ ] 已保存 `btmon -w ble.btsnoop` 的原始输出、退出码与版本/日期（2026-12-16）（D09-new-007）
- [ ] 已核对 RFC 7252 CoAP 的适用版本/章节并标注来源（D09-new-007）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D09-new-007）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D09-new-007）

## 延伸阅读（D09-new-007）

- 配套深化页：[r05-deepen-007-skill-ble-triage-routing-context.md](r05-deepen-007-skill-ble-triage-routing-context.md)
- 同模块关联：[r05-012-agent-handoff-protocol.md](r05-012-agent-handoff-protocol.md)
- 跨模块阅读 D12：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D11）：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)
- 跨模块入口（D14）：[r05-001-verify-register-address.md](../d14-hallucination-verification/r05-001-verify-register-address.md)

## 来源与访问日期（D09-new-007）

以下来源用于「CoAP 与 Thread/Matter 入网场景下的Skill…」 口径核对（记录 D09-new-007），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- RFC 7252 CoAP：[https://www.rfc-editor.org/rfc/rfc7252.html](https://www.rfc-editor.org/rfc/rfc7252.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-007）
- ESP-IDF OpenThread 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_openthread.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-007）
- OpenThread CLI 参考：[https://openthread.io/reference/cli/index](https://openthread.io/reference/cli/index)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-007）
- OpenThread Thread 入门：[https://openthread.io/guides/thread-primer](https://openthread.io/guides/thread-primer)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-007）
- CSA Matter 概览：[https://csa-iot.org/all-solutions/matter/](https://csa-iot.org/all-solutions/matter/)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-007）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-007）

---

**上一篇**：[MCP 日志分析工具：Wi-Fi 配网实战](./r05-006-mcp-log-analyzer.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Skill：MQTT/TLS 断连排错——面向抓包分析的操作与验收](./r05-008-skill-mqtt-debug.md)
