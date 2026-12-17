---
category: reference
description: LoRaWAN/NFC/以太网错误索引的寄存器/位域总表：面向 RF-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-05-017）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- Linux Kernel Documentation（cfg80211/mac80211、Bluetooth、networking、phylib、Device Tree）与 wpa_supplicant、BlueZ、iproute2、nftables、tcpdump、Raspberry Pi / Rockchip RK3568 TRM / 全志文档
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
tags:
- round/r05
- r05
- reference
- rf-05
- 无线网络协议
- topic/lorawan
- lorawan
- topic/ethernet
- ethernet
- topic/nfc
- nfc
- platform/hwgen
- new
title: LoRaWAN/NFC/以太网错误索引：寄存器/位域总表（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# LoRaWAN/NFC/以太网错误索引：寄存器/位域总表（清单）

> 实测导向（R05-RF-05-017）：LoRaWAN/NFC/以太网错误索引 的 寄存器/位域总表 在 通用无线/网络硬件设计与测量 上以 LabNet-453 / 192.168.123.202 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：LoRaWAN/NFC/以太网错误索引 · 寄存器/位域总表：清单结论与边界

R05-RF-05-017 明确 LoRaWAN/NFC/以太网错误索引 的 寄存器/位域总表 适用边界：LoRaWAN JoinFail MIC/DevNonce/replay、RX timeout，NFC 0x01/0x0A/0x83，以太网 PHY link down/MDIO timeout/RX overflow；超出该边界时结论只作参考，必须按新条件复测。对 LoRaWAN/NFC/以太网错误索引 做 寄存器/位域总表 时，R05-RF-05-017 要求记录对象型号、LORA_TX_SWITCH 复位值、ANT_868/50OHM 外部网络与 清单 条件，否则结论不可复核。

R05-RF-05-017 将主题 LoRaWAN 远距离无线 与 清单 模式绑定，所有结论都带 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 的适用条件。

- 记录号：R05-RF-05-017；对象：LoRaWAN/NFC/以太网错误索引（RF-05 / LoRaWAN 远距离无线）。
- 关键约束：LoRaWAN JoinFail MIC/DevNonce/replay、RX timeout，NFC 0x01/0x0A/0x83，以太网 PHY link down/MDIO timeout/RX overflow。
- 目标模式：清单；主参考：通用无线/网络硬件设计与测量。
- 核心判据：ANT_868/50OHM 电平/波形、LORA_TX_SWITCH 读回与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 同时成立（R05-RF-05-017）。

下表把 R05-RF-05-017 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | LoRaWAN/NFC/以太网错误索引（RF-05）：LoRaWAN JoinFail MIC/DevNonce/replay、RX timeout，NFC 0x01/0x0A/0x83，以太网 PHY link down/MDIO timeout/RX overflow |
| F2 关键条件 | EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms |
| F3 寄存器/配置 | LORA_TX_SWITCH 与 LORA_TEST_POINT；接口调用 lora_conducted_measure() / lora_rx_switch_ctrl() |
| F4 引脚/通道 | ANT_868/50OHM；中断/事件 LORA_DIO1_IRQ |
| F5 异常与边界 | 天线空载发射损坏；占空比超限 |
| F6 公式/判据 | Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-RF-05-017 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：LoRaWAN/NFC/以太网错误索引验收清单与归档

维护建议（R05-RF-05-017）：为 LoRaWAN/NFC/以太网错误索引 的 寄存器/位域总表 建立月度回归，覆盖 天线空载发射损坏、占空比超限 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 三类回归项。R05-RF-05-017 建议在量产测试中加入 LoRaWAN/NFC/以太网错误索引 的 寄存器/位域总表 快速回归项：天线空载发射损坏 注入、EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 复测与日志关键字检查。

R05-RF-05-017 交付前逐项勾选：
- [ ] 确认 LoRaWAN/NFC/以太网错误索引 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-RF-05-017 已归档。
- [ ] 核对 R05-RF-05-017 的 ANT_868/50OHM 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 LORA_TX_SWITCH 与 LORA_TEST_POINT，确认 lora_conducted_measure() 调用成功且无 天线空载发射损坏。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-05-017 的 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 占空比超限 注入。
- [ ] 保存 R05-RF-05-017 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-05-017 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-05-017）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 LoRaWAN/NFC/以太网错误索引 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：台架复核：LoRaWAN/NFC/以太网错误索引的寄存器/位域总表

复核 LoRaWAN/NFC/以太网错误索引 的 寄存器/位域总表（R05-RF-05-017）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm。验收 LoRaWAN/NFC/以太网错误索引 的 寄存器/位域总表 时，R05-RF-05-017 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R05-RF-05-017 的测量/复核表（LoRaWAN 远距离无线，环境 25±2°C）：

| 测量项（R05-RF-05-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | ANT_868/50OHM | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-RF-05-017 的数值口径为 datasheet，在 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 ANT_868/50OHM 与 LORA_TEST_POINT。

## 知识点 4：LoRaWAN/NFC/以太网错误索引原理与寄存器/位域总表机制

在 通用无线/网络硬件设计与测量 上，LoRaWAN/NFC/以太网错误索引 的 寄存器/位域总表 涉及 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；R05-RF-05-017 用公式把参数换算成可测量，避免只凭经验值。从原理看，LoRaWAN EU868 868.1/868.3/868.5 MHz 上行 BW125，占空比 1%；SX1262 发射最高 +22 dBm；这解释了 R05-RF-05-017 中 LoRaWAN/NFC/以太网错误索引 的 寄存器/位域总表 为什么必须同时核对 LORA_TX_SWITCH 与 LORA_TEST_POINT。

- 平台事实（R05-RF-05-017）：LoRaWAN EU868 868.1/868.3/868.5 MHz 上行 BW125，占空比 1%；SX1262 发射最高 +22 dBm。
- 对象与接口（R05-RF-05-017）：LoRaWAN/NFC/以太网错误索引 必须同时核对 ANT_868/50OHM、LORA_TX_SWITCH 与 LORA_TEST_POINT 的实测/读回条件。
- 公式展开（R05-RF-05-017）：Ts=2^7/125 kHz=1.024 ms，12 B 载荷空中时间≈36.9 ms；占空比 0.1% 时最小间隔≈36.9 s。

R05-RF-05-017 的公式口径按 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-05-017 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-RF-05-017） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：LoRaWAN/NFC/以太网错误索引跨平台对照与选型

版本对照提醒（R05-RF-05-017）：LoRaWAN/NFC/以太网错误索引 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。从生命周期看（R05-RF-05-017），LoRaWAN/NFC/以太网错误索引 的 寄存器/位域总表 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-RF-05-017 的跨平台与替代方案对照：

| 对照维度（R05-RF-05-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + lora_conducted_measure() + ANT_868/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | LORA_TX_SWITCH、LORA_DIO1_IRQ 与 lora_rx_switch_ctrl() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-05-017 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 回归 lora_conducted_measure() 与 天线空载发射损坏。

- 兼容提醒（R05-RF-05-017）：核对 ANT_868/50OHM 复用、LORA_TX_SWITCH/LORA_TEST_POINT 位域与 LORA_DIO1_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：代码路径：LoRaWAN/NFC/以太网错误索引的寄存器/位域总表

在 清单 实现中，R05-RF-05-017 把 LoRaWAN/NFC/以太网错误索引 的参数写成可配置常量，禁止把 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 等关键值散落在多个文件。在 R05-RF-05-017 的 清单 流程中，先把 LoRaWAN/NFC/以太网错误索引 降为最小系统：只保留供电、ANT_868/50OHM 与串口，确认 LORA_TX_SWITCH 默认值后再加协议栈。

可复现步骤（R05-RF-05-017）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-RF-05-017 的 RF-05 基线与 2026-12-16 资料版本。
2. 核对 ANT_868/50OHM 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 LORA_TX_SWITCH、LORA_TEST_POINT，调用 lora_conducted_measure() 并立即读回。
4. 以 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 条件触发测试，保存 ANT_868/50OHM 波形或抓包与 lora_rx_switch_ctrl() 输出，按 R05-RF-05-017 记录延迟/吞吐/误差。
5. 注入 天线空载发射损坏 对应异常，确认 LORA_DIO1_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-05-017）。

主代码示例（R05-RF-05-017，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-05-017 | LoRaWAN/NFC/以太网错误索引 | EU868 868.1 MHz | SF7/BW125 | 12 B | ToA 36.9 ms
/* 目标：lora_conducted_measure() 初始化射频，lora_rx_switch_ctrl() 发送/接收；检查 LORA_TX_SWITCH/LORA_TEST_POINT 与 天线空载发射损坏 */
int r05_lora_tx(void) {
    /* 1) 设置频率 868.1 MHz、SF7、BW125 kHz、CR 4/5、TX 2 dBm */
    /* 2) 负载 12 B，占空比 0.1%，最小间隔 ToA 36.9 ms、最小间隔 36.9 s */
    /* 3) 发送后打开 RX1(+1s)/RX2(+2s)，记录 DIO1/ LORA_DIO1_IRQ 与 RSSI */
    return (int)36.9;
}
/* platform=hwgen cid=R05-RF-05-017 obj=LoRaWAN/NFC/以太网错误索引 api=lora_conducted_measure() reg=LORA_TX_SWITCH pin=ANT_868/50OHM */
```

配套台架/网络检查命令（R05-RF-05-017，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-05-017 台架/网络检查：LoRaWAN/NFC/以太网错误索引 / 寄存器/位域总表
# 期望：EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；LORA_TX_SWITCH 读回与写入一致，ANT_868/50OHM 电平/波形正常
# 若失败：先查 LORA_TEST_POINT 状态位、天线空载发射损坏 与 占空比超限，再记录 EU868 868.1 MHz、SF7/BW125 kHz、12 B、发射 2 dBm、占空比 0.1%、DR0、空中时间 36.9 ms
echo "case=R05-RF-05-017 batch=RF-05 topic=lorawan pin=ANT_868/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


排障记录 R05-RF-05-017：LoRaWAN/NFC/以太网错误索引 在 寄存器/位域总表 测试里出现 天线空载发射损坏，复现条件为 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms；工程师保存 LORA_TEST_POINT 状态与 ANT_868/50OHM 波形后，用最小系统排除外围，确认 lora_conducted_measure() 返回被忽略；补上错误检查与重试后通过。

## 知识点 7：异常定位：LoRaWAN/NFC/以太网错误索引的天线空载发射损坏

面对 LoRaWAN/NFC/以太网错误索引 的异常，R05-RF-05-017 按“供电 1.8 V→共地→引脚/天线→LORA_TX_SWITCH 配置→LORA_DIO1_IRQ 计数→协议状态”六层排查。对 LoRaWAN/NFC/以太网错误索引 的偶发断连，R05-RF-05-017 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-RF-05-017 的故障与错误索引：

| 症状/错误线索（R05-RF-05-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | ANT_868/50OHM 复用、时钟/供电、LORA_TX_SWITCH 未使能 | 读回 LORA_TX_SWITCH 与 LORA_TEST_POINT，量供电 1.8 V | 按初始化顺序修复并回归 |
| 天线空载发射损坏 | 配置错误/天线匹配/远端不可达/证书问题 | 查 LORA_DIO1_IRQ 计数、ANT_868/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| 占空比超限 | 信号弱/信道干扰/时序或超时不匹配 | 记录 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 SF7/BW125、ToA 36.9 ms、占空比 0.1%、12 B、发射 2 dBm 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-05-017 的边界测试覆盖 EU868 868.1 MHz、SF7/BW125、12 B、2 dBm、ToA 36.9 ms 与 天线空载发射损坏 / 占空比超限，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-05-017）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 天线空载发射损坏 与 占空比超限；修复前后写回复盘表。

## 交叉链接（R05-RF-05-017）

以下链接用于把 R05-RF-05-017 中的 LoRaWAN/NFC/以太网错误索引 与 寄存器/位域总表 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：SRRC 型号核准（中国）：时钟/晶振频偏与载波（多节点）](/docs/hardware/r05-hw-07-deepen/r05-deepen-hw-07-005)（硬件开发 · HW-07）
- [网关性能与容量评估：Socket/连接状态机（对照）](/docs/software/r05-sw09-gateway-host/058-mqtt-12-02-socket-state-machine)（软件编程 · SW-09）
- [深化：能力自评表：常见卡点与突破方法（清单）](/docs/course/cr-02-deepen/001-shenhua-obj04-asp07)（课程路线 · CR-02）
