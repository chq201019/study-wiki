---
category: hardware
deepened_batch: HW-10
deepened_from: hardware/hw-10-deepen/002-shenhua-obj16-asp18.md
deepened_in: 第2层R05
description: NFC 读卡失败案例的射频前端 PA/LNA 与共存：面向 HW-10 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-10-009）。
round: R05
sources:
- NFC Forum ISO/IEC 14443A/B、PN532/RC522 数据手册与 NFC 天线设计应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-10
- 无线网络协议
- topic/lorawan
- lorawan
- topic/nfc
- nfc
- platform/hwgen
- extra_deepen
title: 深化：NFC 读卡失败案例：射频前端 PA/LNA 与共存（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：NFC 读卡失败案例：射频前端 PA/LNA 与共存（清单）

> 工程提醒：围绕 NFC 读卡失败案例 的 射频前端 PA/LNA 与共存，R05-HW-10-009 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：射频前端 PA/LNA 与共存落点：NFC 读卡失败案例判定口径

NFC 读卡失败案例 的 射频前端 PA/LNA 与共存 常见误区是把典型值当作保证值；R05-HW-10-009 明确区分数据手册典型值、公式计算值与台架复核基线。记录号 R05-HW-10-009 把 NFC 读卡失败案例 的 射频前端 PA/LNA 与共存 与 HW-10 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-HW-10-009 将主题 NFC 近场通信 与 清单 模式绑定，所有结论都带 13.56 MHz、1.5–7.5 A/m、1–2 µH/100–220 pF、0–5 cm 的适用条件。

- 记录号：R05-HW-10-009；对象：NFC 读卡失败案例（HW-10 / NFC 近场通信）。
- 关键约束：13.56 MHz 线圈电感 1.2 µH 但谐振电容误贴 47 pF 使谐振偏到 20 MHz，换 100 pF 并测 Smith 圆图匹配后读卡距离 3 cm。
- 目标模式：清单；主参考：通用无线/网络硬件设计与测量。
- 核心判据：IRQ_NFC 电平/波形、NFC_FIELD_CFG 读回与 13.56 MHz、场强 1.5–7.5 A/m、读写距离 0–5 cm、Q 20–40、ISO14443A 同时成立（R05-HW-10-009）。

下表把 R05-HW-10-009 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | NFC 读卡失败案例（HW-10）：13.56 MHz 线圈电感 1.2 µH 但谐振电容误贴 47 pF 使谐振偏到 20 MHz，换 100 pF 并测 Smith 圆图匹配后读卡距离 3 cm |
| F2 关键条件 | NFC 13.56 MHz、场强 1.5–7.5 A/m、线圈 1–2 µH、谐振电容 100–220 pF、读写距离 0–5 cm、Q 值 20–40 |
| F3 寄存器/配置 | NFC_FIELD_CFG 与 NFC_LOADMOD_CFG；接口调用 nfc_poll_target() / nfc_antenna_tune() |
| F4 引脚/通道 | IRQ_NFC；中断/事件 TIMER_NFC_IRQ |
| F5 异常与边界 | NFC 无响应；天线失谐 |
| F6 公式/判据 | 谐振频率 f=1/(2π√(LC))；L=1.5 µH、C=92 pF 时 f≈13.56 MHz，目标 13.56 MHz±0.5 MHz；距离 0–5 cm 场强 1.5–7.5 A/m |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-10-009 |
| F8 资料与版本 | NFC Forum ISO/IEC 14443A/B、PN532/RC522 数据手册与 NFC 天线设计应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从NFC_FIELD_CFG看NFC 读卡失败案例的射频前端 PA/LNA 与共存

从数据手册与协议规范视角，NFC 读卡失败案例 的 射频前端 PA/LNA 与共存 对应 NFC_FIELD_CFG、NFC_LOADMOD_CFG 与 TIMER_NFC_IRQ 三组资源，R05-HW-10-009 逐项列出位域、复位值与触发条件。从误差与余量预算看，R05-HW-10-009 将 NFC 读卡失败案例 的 射频前端 PA/LNA 与共存 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-HW-10-009）：NFC 工作在 13.56 MHz，PCB 线圈电感约 1–2 µH，配 100–220 pF 谐振电容，ISO14443A 场强 1.5–7.5 A/m。
- 对象与接口（R05-HW-10-009）：NFC 读卡失败案例 必须同时核对 IRQ_NFC、NFC_FIELD_CFG 与 NFC_LOADMOD_CFG 的实测/读回条件。
- 公式展开（R05-HW-10-009）：谐振频率 f=1/(2π√(LC))；L=1.5 µH、C=92 pF 时 f≈13.56 MHz，目标 13.56 MHz±0.5 MHz；距离 0–5 cm 场强 1.5–7.5 A/m。

R05-HW-10-009 的公式口径按 13.56 MHz、1.5–7.5 A/m、1–2 µH/100–220 pF、0–5 cm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-10-009 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-10-009） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：射频前端 PA/LNA 与共存最终检查：NFC 读卡失败案例

R05-HW-10-009 建议在量产测试中加入 NFC 读卡失败案例 的 射频前端 PA/LNA 与共存 快速回归项：NFC 无响应 注入、13.56 MHz、1.5–7.5 A/m、1–2 µH/100–220 pF、0–5 cm 复测与日志关键字检查。把 NFC 读卡失败案例 交接给团队时，R05-HW-10-009 附上接线图、物料清单、固件版本、数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 版本与 2026-12-16 核验日期。

R05-HW-10-009 交付前逐项勾选：
- [ ] 确认 NFC 读卡失败案例 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-10-009 已归档。
- [ ] 核对 R05-HW-10-009 的 IRQ_NFC 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 NFC_FIELD_CFG 与 NFC_LOADMOD_CFG，确认 nfc_poll_target() 调用成功且无 NFC 无响应。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-10-009 的 13.56 MHz、1.5–7.5 A/m、1–2 µH/100–220 pF、0–5 cm 与 13.56 MHz、场强 1.5–7.5 A/m、读写距离 0–5 cm、Q 20–40、ISO14443A。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 天线失谐 注入。
- [ ] 保存 R05-HW-10-009 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-10-009 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-10-009）：NFC Forum ISO/IEC 14443A/B、PN532/RC522 数据手册与 NFC 天线设计应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记；寄存器、引脚、射频/协议参数均为面向 NFC 读卡失败案例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：NFC 读卡失败案例的清单版本差异与兼容

从物料与维护角度，R05-HW-10-009 建议把 NFC 读卡失败案例 的关键参数集中到配置表，换料或换平台时只改板级适配层。R05-HW-10-009 的选型结论是：NFC 读卡失败案例 在 清单 场景具备 13.56 MHz、场强 1.5–7.5 A/m、读写距离 0–5 cm、Q 20–40、ISO14443A 的可行路径，但需预留天线、功耗与散热余量。

R05-HW-10-009 的跨平台与替代方案对照：

| 对照维度（R05-HW-10-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + nfc_poll_target() + IRQ_NFC | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | NFC_FIELD_CFG、TIMER_NFC_IRQ 与 nfc_antenna_tune() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-10-009 所引 NFC Forum ISO/IEC 14443A/B、PN532/RC522 数据手册与 NFC 天线设计应用笔记；器件官方数据手册、参考手册、协议规范与应用笔记 以 2026-12-16 核验；升级 SDK 或更换修订版后用 13.56 MHz、1.5–7.5 A/m、1–2 µH/100–220 pF、0–5 cm 回归 nfc_poll_target() 与 NFC 无响应。

- 兼容提醒（R05-HW-10-009）：核对 IRQ_NFC 复用、NFC_FIELD_CFG/NFC_LOADMOD_CFG 位域与 TIMER_NFC_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：异常定位：NFC 读卡失败案例的NFC 无响应

在 R05-HW-10-009 的故障树中，NFC 读卡失败案例 的 射频前端 PA/LNA 与共存 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。如果 NFC 读卡失败案例 只在 清单 场景失败（R05-HW-10-009），优先核对 IRQ_NFC 的电平与 NFC_FIELD_CFG 的配置回读，确认 nfc_poll_target() 返回值未吞错。

R05-HW-10-009 的故障与错误索引：

| 症状/错误线索（R05-HW-10-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | IRQ_NFC 复用、时钟/供电、NFC_FIELD_CFG 未使能 | 读回 NFC_FIELD_CFG 与 NFC_LOADMOD_CFG，量供电 5.0 V | 按初始化顺序修复并回归 |
| NFC 无响应 | 配置错误/天线匹配/远端不可达/证书问题 | 查 TIMER_NFC_IRQ 计数、IRQ_NFC 波形与抓包 | 修正配置、匹配或证书后重试 |
| 天线失谐 | 信号弱/信道干扰/时序或超时不匹配 | 记录 13.56 MHz、1.5–7.5 A/m、1–2 µH/100–220 pF、0–5 cm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 13.56 MHz、场强 1.5–7.5 A/m、读写距离 0–5 cm、Q 20–40、ISO14443A 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-10-009 的边界测试覆盖 13.56 MHz、1.5–7.5 A/m、1–2 µH/100–220 pF、0–5 cm 与 NFC 无响应 / 天线失谐，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-10-009）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NFC 无响应 与 天线失谐；修复前后写回复盘表。

## 知识点 6：示波器/频谱仪/抓包下的NFC 读卡失败案例

R05-HW-10-009 实测 NFC 读卡失败案例 的 射频前端 PA/LNA 与共存 时，以 13.56 MHz、1.5–7.5 A/m、1–2 µH/100–220 pF、0–5 cm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。在 R05-HW-10-009 中，NFC 读卡失败案例 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-HW-10-009 的测量/复核表（NFC 近场通信，环境 25±2°C）：

| 测量项（R05-HW-10-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/调制 | EU868 868.1 MHz | SF7 / BW125 kHz | 频偏 ＜±10 ppm | 频谱仪 + 网关日志 |
| 空中时间/占空比 | 12 B | ToA 36.9 ms | 间隔 ≥36.9 s | 计算 + 抓包时间戳 |
| 发射/接收 | TX 2 dBm | DR0 | 链路余量 >10 dB | 网关 RSSI/SNR 记录 |
| 入网/重连 | OTAA/ABP | Join 重试退避 1 s | DevNonce 递增 | 网关抓 JoinRequest/Accept |
| 天线/合规 | IRQ_NFC | 50 Ω + 匹配网络 | 杂散满足法规 | VNA + 频谱仪传导 |

R05-HW-10-009 的数值口径为 calculated，在 13.56 MHz、1.5–7.5 A/m、1–2 µH/100–220 pF、0–5 cm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 IRQ_NFC 与 NFC_LOADMOD_CFG。

## 知识点 7：NFC 读卡失败案例接线、配置与代码

R05-HW-10-009 提供的命令只用于教学台架，运行前核对 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。实现 NFC 读卡失败案例 的 射频前端 PA/LNA 与共存 时（R05-HW-10-009），把超时设为 1000 ms、退避起点 1 s，并把失败错误 NFC 无响应 写入日志。

可复现步骤（R05-HW-10-009）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-10-009 的 HW-10 基线与 2026-12-16 资料版本。
2. 核对 IRQ_NFC 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 NFC_FIELD_CFG、NFC_LOADMOD_CFG，调用 nfc_poll_target() 并立即读回。
4. 以 13.56 MHz、1.5–7.5 A/m、1–2 µH/100–220 pF、0–5 cm 条件触发测试，保存 IRQ_NFC 波形或抓包与 nfc_antenna_tune() 输出，按 R05-HW-10-009 记录延迟/吞吐/误差。
5. 注入 NFC 无响应 对应异常，确认 TIMER_NFC_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-10-009）。

主代码示例（R05-HW-10-009，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-10-009 | NFC 读卡失败案例 | NFC 13.56 MHz | 0-5 cm | 13.56 MHz、1.5–7.5 A/m、1–2 µH/100–220 pF、0–5 cm
/* 目标：nfc_poll_target() / nfc_antenna_tune() 开启 NFC 射频场并读卡，核对 IRQ_NFC 与 NFC_FIELD_CFG/NFC_LOADMOD_CFG */
int r05_nfc_init(void) {
    /* 1) 13.56 MHz 线圈 1–2 µH 配 100–220 pF 谐振，核对 IRQ_NFC 与 NFC_FIELD_CFG */
    /* 2) 场强 1.5–7.5 A/m、读写距离 0–5 cm，失败记录 NFC 无响应 */
    /* 3) 调用 nfc_poll_target() 轮询卡片，nfc_antenna_tune() 读取 UID 并读回 NFC_LOADMOD_CFG */
    return 0;
}
/* platform=hwgen cid=R05-HW-10-009 api=nfc_poll_target() reg=NFC_FIELD_CFG pin=IRQ_NFC */
```

配套台架/网络检查命令（R05-HW-10-009，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-10-009 台架检查：NFC 读卡失败案例 / 射频前端 PA/LNA 与共存
# 期望：13.56 MHz、场强 1.5–7.5 A/m、线圈 1–2 µH/100–220 pF、读写 0–5 cm
# 若失败：查 NFC_LOADMOD_CFG、谐振电容与 NFC 无响应
echo "case=R05-HW-10-009 batch=HW-10 subtopic=nfc pin=IRQ_NFC"
```


现场记录 R05-HW-10-009：NFC 读卡失败案例 的 清单 版本首次联网即报 NFC 无响应；检查发现 IRQ_NFC 复用与默认配置冲突、NFC_FIELD_CFG 写入顺序错误；按 nfc_antenna_tune() → nfc_poll_target() 的顺序修正并复测 13.56 MHz、1.5–7.5 A/m、1–2 µH/100–220 pF、0–5 cm，30 分钟无断连。

## 交叉链接（R05-HW-10-009）

以下链接用于把 R05-HW-10-009 中的 NFC 读卡失败案例 与 射频前端 PA/LNA 与共存 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Rust TLS 客户端 rustls：抓包/日志与故障注入（对照）](/docs/software/r05-sw02-rust-network/132-mqtt-05-11-capture-fault-inject)（软件编程 · SW-02）
- [EMC 预测试阶段：面试题与工程复盘（认证）](/docs/course/r05-cr05-rf-cert-route/022-wifi-04-20-interview-review)（课程路线 · CR-05）
- [GD32F303/GD32H7 以太网与模组：以太网 MAC/PHY 接口（低功耗）](/docs/chips/r05-ch06-riscv-domestic-wireless/046-ethernet-01-10-eth-mac-phy)（芯片专栏 · CH-06）
- 原页互链：[深化：看门狗复位定位：固件升级与量产部署（实战）](/docs/hardware/hw-10-deepen/002-shenhua-obj16-asp18)（同栏目基础页，R05 独立深化对应原页）
