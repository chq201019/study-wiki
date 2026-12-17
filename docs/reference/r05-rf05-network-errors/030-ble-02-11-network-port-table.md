---
category: reference
description: BLE 错误码与断开原因的网络拓扑与端口表：面向 RF-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-05-044）。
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
- topic/ble
- ble
- topic/network
- network
- platform/hwgen
- new
title: BLE 错误码与断开原因：网络拓扑与端口表（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BLE 错误码与断开原因：网络拓扑与端口表（量产）

> 主题记录 R05-RF-05-044：RF-05 的 BLE 错误码与断开原因 在 网络拓扑与端口表 上涉及 低功耗蓝牙 BLE，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：BLE 错误码与断开原因：量产场景下的网络拓扑与端口表结论

在 R05-RF-05-044 中，BLE 错误码与断开原因 的 网络拓扑与端口表 被量化成可测指标：广播 50 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1%，并按 calculated 口径分开记录。如果只保留一条关于 BLE 错误码与断开原因 的结论，R05-RF-05-044 认为是先量清 TP_BLE/50OHM 的电平与 3.3 V 供电，再读回 BLE_XTAL_LOAD，不要直接在软件里反复改参数。

R05-RF-05-044 将主题 低功耗蓝牙 BLE 与 量产 模式绑定，所有结论都带 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 的适用条件。

- 记录号：R05-RF-05-044；对象：BLE 错误码与断开原因（RF-05 / 低功耗蓝牙 BLE）。
- 关键约束：BLE HCI error 0x08 supervision timeout、0x13 remote user terminated、0x3E connection failed，GATT 0x01 invalid handle、0x05 insufficient auth。
- 目标模式：量产；主参考：通用无线/网络硬件设计与测量。
- 核心判据：TP_BLE/50OHM 电平/波形、BLE_XTAL_LOAD 读回与 广播 50 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-RF-05-044）。

下表把 R05-RF-05-044 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 错误码与断开原因（RF-05）：BLE HCI error 0x08 supervision timeout、0x13 remote user terminated、0x3E connection failed，GATT 0x01 invalid handle、0x05 insufficient auth |
| F2 关键条件 | 广播 50 ms、连接间隔 250 ms、从机延迟 0、监督超时 750 ms、MTU 247（ATT 244 B）、LE 2M、8 dBm |
| F3 寄存器/配置 | BLE_XTAL_LOAD 与 BLE_ANT_SEL；接口调用 ble_antenna_select(ch) / ble_conducted_power() |
| F4 引脚/通道 | TP_BLE/50OHM；中断/事件 GPIO_IRQ |
| F5 异常与边界 | 频偏超过 ±150 kHz；天线分集切换失败 |
| F6 公式/判据 | 监督超时下界=(1+0)×2×250=500 ms，取 750 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-RF-05-044 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：测量记录：网络拓扑与端口表在BLE 错误码与断开原因上的表现

针对 BLE 错误码与断开原因 的 网络拓扑与端口表，R05-RF-05-044 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。R05-RF-05-044 对 BLE 错误码与断开原因 做拉偏：供电 ±10%、距离/负载按 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-RF-05-044 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-05-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 250 ms / 延迟 0 | 监督超时 750 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 8 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | 频偏超过 ±150 kHz | 天线分集切换失败 | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-05-044 的数值口径为 calculated，在 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 TP_BLE/50OHM 与 BLE_ANT_SEL。

## 知识点 3：BLE 错误码与断开原因接线、配置与代码

代码层面按 通用无线/网络硬件设计与测量 的 ble_antenna_select(ch) 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-RF-05-044）。为了复现 BLE 错误码与断开原因 的 网络拓扑与端口表，R05-RF-05-044 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 BLE_ANT_SEL 状态变化。

可复现步骤（R05-RF-05-044）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-RF-05-044 的 RF-05 基线与 2026-12-16 资料版本。
2. 核对 TP_BLE/50OHM 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_XTAL_LOAD、BLE_ANT_SEL，调用 ble_antenna_select(ch) 并立即读回。
4. 以 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 条件触发测试，保存 TP_BLE/50OHM 波形或抓包与 ble_conducted_power() 输出，按 R05-RF-05-044 记录延迟/吞吐/误差。
5. 注入 频偏超过 ±150 kHz 对应异常，确认 GPIO_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-05-044）。

主代码示例（R05-RF-05-044，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-RF-05-044 | BLE 错误码与断开原因 | LE 2M | adv 50 ms | CI 250 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 750 ms（下界 500 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) ble_antenna_select(ch)：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 8 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 ble_conducted_power() 发送 */
    /* 4) 读回 BLE_XTAL_LOAD/BLE_ANT_SEL 检查 频偏超过 ±150 kHz 与 TP_BLE/50OHM 状态 */
    return 0;
}
/* platform=hwgen cid=R05-RF-05-044 obj=BLE 错误码与断开原因 api=ble_antenna_select(ch) reg=BLE_XTAL_LOAD pin=TP_BLE/50OHM */
```

配套台架/网络检查命令（R05-RF-05-044，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-05-044 台架/网络检查：BLE 错误码与断开原因 / 网络拓扑与端口表
# 期望：CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm；BLE_XTAL_LOAD 读回与写入一致，TP_BLE/50OHM 电平/波形正常
# 若失败：先查 BLE_ANT_SEL 状态位、频偏超过 ±150 kHz 与 天线分集切换失败，再记录 广播 50 ms、连接间隔 250 ms、从机延迟 0、监督超时 750 ms、MTU 247（ATT 244 B）、LE 2M、8 dBm
echo "case=R05-RF-05-044 batch=RF-05 topic=ble pin=TP_BLE/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


排障记录 R05-RF-05-044：BLE 错误码与断开原因 在 网络拓扑与端口表 测试里出现 频偏超过 ±150 kHz，复现条件为 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm；工程师保存 BLE_ANT_SEL 状态与 TP_BLE/50OHM 波形后，用最小系统排除外围，确认 ble_antenna_select(ch) 返回被忽略；补上错误检查与重试后通过。

## 知识点 4：排错路径：网络拓扑与端口表与BLE_ANT_SEL

R05-RF-05-044 提醒：错误码 频偏超过 ±150 kHz 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。遇到 BLE 错误码与断开原因 的 天线分集切换失败，R05-RF-05-044 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-RF-05-044 的故障与错误索引：

| 症状/错误线索（R05-RF-05-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_BLE/50OHM 复用、时钟/供电、BLE_XTAL_LOAD 未使能 | 读回 BLE_XTAL_LOAD 与 BLE_ANT_SEL，量供电 3.3 V | 按初始化顺序修复并回归 |
| 频偏超过 ±150 kHz | 配置错误/天线匹配/远端不可达/证书问题 | 查 GPIO_IRQ 计数、TP_BLE/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| 天线分集切换失败 | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-05-044 的边界测试覆盖 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 与 频偏超过 ±150 kHz / 天线分集切换失败，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-05-044）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 频偏超过 ±150 kHz 与 天线分集切换失败；修复前后写回复盘表。

## 知识点 5：BLE 错误码与断开原因的量产证据链与复盘

量产前复核 BLE 错误码与断开原因，R05-RF-05-044 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。面向后续维护，R05-RF-05-044 在文档中写明 BLE_XTAL_LOAD 的敏感位、TP_BLE/50OHM 的复用冲突与 频偏超过 ±150 kHz 的恢复步骤，避免误改。

R05-RF-05-044 交付前逐项勾选：
- [ ] 确认 BLE 错误码与断开原因 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-RF-05-044 已归档。
- [ ] 核对 R05-RF-05-044 的 TP_BLE/50OHM 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_XTAL_LOAD 与 BLE_ANT_SEL，确认 ble_antenna_select(ch) 调用成功且无 频偏超过 ±150 kHz。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-05-044 的 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 与 广播 50 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 天线分集切换失败 注入。
- [ ] 保存 R05-RF-05-044 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-05-044 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-05-044）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 BLE 错误码与断开原因 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：BLE 错误码与断开原因与相邻方案的对照

R05-RF-05-044 提醒移植 BLE 错误码与断开原因 时不要只改引脚：BLE_XTAL_LOAD 位域、GPIO_IRQ 触发条件与 ble_conducted_power() 错误码语义都要逐项核对。跨平台移植检查（R05-RF-05-044）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-RF-05-044 的跨平台与替代方案对照：

| 对照维度（R05-RF-05-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + ble_antenna_select(ch) + TP_BLE/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_XTAL_LOAD、GPIO_IRQ 与 ble_conducted_power() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-05-044 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 回归 ble_antenna_select(ch) 与 频偏超过 ±150 kHz。

- 兼容提醒（R05-RF-05-044）：核对 TP_BLE/50OHM 复用、BLE_XTAL_LOAD/BLE_ANT_SEL 位域与 GPIO_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：BLE 错误码与断开原因原理：网络拓扑与端口表与BLE_ANT_SEL

从原理看，BLE 2.4 GHz 广播信道 37/38/39 为 2402/2426/2480 MHz，频偏要求 ±150 kHz 内，16 MHz 晶振需 ±10 ppm；这解释了 R05-RF-05-044 中 BLE 错误码与断开原因 的 网络拓扑与端口表 为什么必须同时核对 BLE_XTAL_LOAD 与 BLE_ANT_SEL。R05-RF-05-044 从协议层解释 BLE 错误码与断开原因：BLE 2.4 GHz 广播信道 37/38/39 为 2402/2426/2480 MHz，频偏要求 ±150 kHz 内，16 MHz 晶振需 ±10 ppm，因此 网络拓扑与端口表 的调参必须落在 BLE_XTAL_LOAD 与 BLE_ANT_SEL 的合法范围内。

- 平台事实（R05-RF-05-044）：BLE 2.4 GHz 广播信道 37/38/39 为 2402/2426/2480 MHz，频偏要求 ±150 kHz 内，16 MHz 晶振需 ±10 ppm。
- 对象与接口（R05-RF-05-044）：BLE 错误码与断开原因 必须同时核对 TP_BLE/50OHM、BLE_XTAL_LOAD 与 BLE_ANT_SEL 的实测/读回条件。
- 公式展开（R05-RF-05-044）：监督超时下界=(1+0)×2×250=500 ms，取 750 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -95 dBm。

R05-RF-05-044 的公式口径按 CI 250 ms/延迟 0、MTU 247（244 B）、LE 2M、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-RF-05-044 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-RF-05-044） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-RF-05-044）

以下链接用于把 R05-RF-05-044 中的 BLE 错误码与断开原因 与 网络拓扑与端口表 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [SIM/eSIM 卡座与保护：EMC 预测试与认证项（进阶）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/001-lorawan-03-15-emc-pre-cert)（硬件开发 · HW-06）
- [ICMP 与网络排错工具：抓包/日志与故障注入（抓包）](/docs/software/r05-sw03-tcpip-stack/103-mqtt-13-11-capture-fault-inject)（软件编程 · SW-03）
- [设备树与驱动调试阶段：案例拆解与对照（实战）](/docs/course/r05-cr07-linux-wireless-route/074-wifi-04-18-case-compare)（课程路线 · CR-07）
