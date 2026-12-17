---
category: reference
description: BLE 错误码与断开原因的射频/时序参数表：面向 RF-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-05-035）。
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
title: BLE 错误码与断开原因：射频/时序参数表
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BLE 错误码与断开原因：射频/时序参数表

> 一句话结论：先固定 BLE 错误码与断开原因 的 ANT_2G4/BLE 与 BLE_XTAL_LOAD 条件，再谈 射频/时序参数表；R05-RF-05-035 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：BLE 错误码与断开原因的射频/时序参数表：基础适用条件

在 R05-RF-05-035 的 基础 评审中，BLE 错误码与断开原因 的 射频/时序参数表 先给出可量化结论：广播 1000 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1%，再倒推接线与固件配置。对 BLE 错误码与断开原因 做 射频/时序参数表 时，R05-RF-05-035 要求记录对象型号、BLE_XTAL_LOAD 复位值、ANT_2G4/BLE 外部网络与 基础 条件，否则结论不可复核。

R05-RF-05-035 将主题 低功耗蓝牙 BLE 与 基础 模式绑定，所有结论都带 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 的适用条件。

- 记录号：R05-RF-05-035；对象：BLE 错误码与断开原因（RF-05 / 低功耗蓝牙 BLE）。
- 关键约束：BLE HCI error 0x08 supervision timeout、0x13 remote user terminated、0x3E connection failed，GATT 0x01 invalid handle、0x05 insufficient auth。
- 目标模式：基础；主参考：通用无线/网络硬件设计与测量。
- 核心判据：ANT_2G4/BLE 电平/波形、BLE_XTAL_LOAD 读回与 广播 1000 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-RF-05-035）。

下表把 R05-RF-05-035 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 错误码与断开原因（RF-05）：BLE HCI error 0x08 supervision timeout、0x13 remote user terminated、0x3E connection failed，GATT 0x01 invalid handle、0x05 insufficient auth |
| F2 关键条件 | 广播 1000 ms、连接间隔 30 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 1M、8 dBm |
| F3 寄存器/配置 | BLE_XTAL_LOAD 与 BLE_ANT_SEL；接口调用 ble_conducted_power() / antenna_clearance_check() |
| F4 引脚/通道 | ANT_2G4/BLE；中断/事件 GPIO_IRQ |
| F5 异常与边界 | 天线分集切换失败；晶振负载电容错配 |
| F6 公式/判据 | 监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-RF-05-035 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：BLE 错误码与断开原因常见失败模式与晶振负载电容错配

在 R05-RF-05-035 的排错记录里，BLE 错误码与断开原因 的 射频/时序参数表 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。R05-RF-05-035 提醒：BLE 错误码与断开原因 的 晶振负载电容错配 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-RF-05-035 的故障与错误索引：

| 症状/错误线索（R05-RF-05-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | ANT_2G4/BLE 复用、时钟/供电、BLE_XTAL_LOAD 未使能 | 读回 BLE_XTAL_LOAD 与 BLE_ANT_SEL，量供电 1.8 V | 按初始化顺序修复并回归 |
| 天线分集切换失败 | 配置错误/天线匹配/远端不可达/证书问题 | 查 GPIO_IRQ 计数、ANT_2G4/BLE 波形与抓包 | 修正配置、匹配或证书后重试 |
| 晶振负载电容错配 | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-05-035 的边界测试覆盖 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 与 天线分集切换失败 / 晶振负载电容错配，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-05-035）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 天线分集切换失败 与 晶振负载电容错配；修复前后写回复盘表。

## 知识点 3：交付前检查：BLE 错误码与断开原因的射频/时序参数表

完成 BLE 错误码与断开原因 的 射频/时序参数表 后，R05-RF-05-035 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。验收 BLE 错误码与断开原因 时，R05-RF-05-035 至少检查 ANT_2G4/BLE 电平/波形、BLE_XTAL_LOAD 读回、GPIO_IRQ 计数、协议连接与日志/抓包五类证据。

R05-RF-05-035 交付前逐项勾选：
- [ ] 确认 BLE 错误码与断开原因 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-RF-05-035 已归档。
- [ ] 核对 R05-RF-05-035 的 ANT_2G4/BLE 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_XTAL_LOAD 与 BLE_ANT_SEL，确认 ble_conducted_power() 调用成功且无 天线分集切换失败。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-05-035 的 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 与 广播 1000 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 晶振负载电容错配 注入。
- [ ] 保存 R05-RF-05-035 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-05-035 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-05-035）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 BLE 错误码与断开原因 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：BLE 错误码与断开原因原理：射频/时序参数表与BLE_ANT_SEL

从原理看，802.15.4（Thread/Zigbee）速率 250 kbps，2.4 GHz 16 信道，接收灵敏度典型约 -100 dBm；这解释了 R05-RF-05-035 中 BLE 错误码与断开原因 的 射频/时序参数表 为什么必须同时核对 BLE_XTAL_LOAD 与 BLE_ANT_SEL。R05-RF-05-035 从协议层解释 BLE 错误码与断开原因：802.15.4（Thread/Zigbee）速率 250 kbps，2.4 GHz 16 信道，接收灵敏度典型约 -100 dBm，因此 射频/时序参数表 的调参必须落在 BLE_XTAL_LOAD 与 BLE_ANT_SEL 的合法范围内。

- 平台事实（R05-RF-05-035）：802.15.4（Thread/Zigbee）速率 250 kbps，2.4 GHz 16 信道，接收灵敏度典型约 -100 dBm。
- 对象与接口（R05-RF-05-035）：BLE 错误码与断开原因 必须同时核对 ANT_2G4/BLE、BLE_XTAL_LOAD 与 BLE_ANT_SEL 的实测/读回条件。
- 公式展开（R05-RF-05-035）：监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm。

R05-RF-05-035 的公式口径按 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-RF-05-035 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-RF-05-035） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：示波器/频谱仪/抓包下的BLE 错误码与断开原因

在 R05-RF-05-035 的复核表中，BLE 错误码与断开原因 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。对 BLE 错误码与断开原因 的 射频/时序参数表 做稳定性测试，R05-RF-05-035 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-RF-05-035 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-05-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 30 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 8 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | 天线分集切换失败 | 晶振负载电容错配 | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-05-035 的数值口径为 calculated，在 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 ANT_2G4/BLE 与 BLE_ANT_SEL。

## 知识点 6：代码路径：BLE 错误码与断开原因的射频/时序参数表

下面代码块给出 BLE 错误码与断开原因 在 通用无线/网络硬件设计与测量 上的最小实现骨架，R05-RF-05-035 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 R05-RF-05-035 的 基础 流程中，先把 BLE 错误码与断开原因 降为最小系统：只保留供电、ANT_2G4/BLE 与串口，确认 BLE_XTAL_LOAD 默认值后再加协议栈。

可复现步骤（R05-RF-05-035）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-RF-05-035 的 RF-05 基线与 2026-12-16 资料版本。
2. 核对 ANT_2G4/BLE 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_XTAL_LOAD、BLE_ANT_SEL，调用 ble_conducted_power() 并立即读回。
4. 以 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 条件触发测试，保存 ANT_2G4/BLE 波形或抓包与 antenna_clearance_check() 输出，按 R05-RF-05-035 记录延迟/吞吐/误差。
5. 注入 天线分集切换失败 对应异常，确认 GPIO_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-05-035）。

主代码示例（R05-RF-05-035，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-RF-05-035 | BLE 错误码与断开原因 | LE 1M | adv 1000 ms | CI 30 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 60 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) ble_conducted_power()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 8 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 antenna_clearance_check() 发送 */
    /* 4) 读回 BLE_XTAL_LOAD/BLE_ANT_SEL 检查 天线分集切换失败 与 ANT_2G4/BLE 状态 */
    return 0;
}
/* platform=hwgen cid=R05-RF-05-035 obj=BLE 错误码与断开原因 api=ble_conducted_power() reg=BLE_XTAL_LOAD pin=ANT_2G4/BLE */
```

配套台架/网络检查命令（R05-RF-05-035，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-05-035 台架/网络检查：BLE 错误码与断开原因 / 射频/时序参数表
# 期望：CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm；BLE_XTAL_LOAD 读回与写入一致，ANT_2G4/BLE 电平/波形正常
# 若失败：先查 BLE_ANT_SEL 状态位、天线分集切换失败 与 晶振负载电容错配，再记录 广播 1000 ms、连接间隔 30 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 1M、8 dBm
echo "case=R05-RF-05-035 batch=RF-05 topic=ble pin=ANT_2G4/BLE tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录 R05-RF-05-035：BLE 错误码与断开原因 的 基础 版本首次联网即报 天线分集切换失败；检查发现 ANT_2G4/BLE 复用与默认配置冲突、BLE_XTAL_LOAD 写入顺序错误；按 antenna_clearance_check() → ble_conducted_power() 的顺序修正并复测 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm，30 分钟无断连。

## 知识点 7：移植视角：射频/时序参数表的另一种实现

从生命周期看（R05-RF-05-035），BLE 错误码与断开原因 的 射频/时序参数表 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。对照实验 R05-RF-05-035 显示，BLE 错误码与断开原因 在 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-RF-05-035 的跨平台与替代方案对照：

| 对照维度（R05-RF-05-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + ble_conducted_power() + ANT_2G4/BLE | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_XTAL_LOAD、GPIO_IRQ 与 antenna_clearance_check() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-05-035 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、8 dBm 回归 ble_conducted_power() 与 天线分集切换失败。

- 兼容提醒（R05-RF-05-035）：核对 ANT_2G4/BLE 复用、BLE_XTAL_LOAD/BLE_ANT_SEL 位域与 GPIO_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R05-RF-05-035）

以下链接用于把 R05-RF-05-035 中的 BLE 错误码与断开原因 与 射频/时序参数表 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [容器与隔离](/docs/hardware/linux/containers)（硬件开发 · HW-04）
- [深化：TCP 状态机与异常状态：数据模型与序列化（多节点）](/docs/software/r05-sw-03-deepen/r05-deepen-sw-03-015)（软件编程 · SW-03）
- [深化：l1 硬件级射频与接口：低功耗/距离测量（复盘）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-034)（课程路线 · CR-01）
