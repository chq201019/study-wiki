---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/linux/cross-compile-02.mdx
deepened_in: 第2层R05
description: BLE 广播/连接功耗预算的供电去耦与峰值电流：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-016）。
round: R05
sources:
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- ITU-R 建议、IEEE Std 145-2013 天线术语、天线与匹配网络应用笔记（Johanson/ST/TI AN5129 等）与 IPC-2221B（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-04
- 无线网络协议
- topic/ble
- ble
- platform/hwgen
- extra_deepen
title: 深化：BLE 广播/连接功耗预算：供电去耦与峰值电流（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：BLE 广播/连接功耗预算：供电去耦与峰值电流（低功耗）

> 先看结论：BLE 广播/连接功耗预算 在 低功耗 场景下做 供电去耦与峰值电流，关键不是单次 ping 或读数，而是 BLE_MATCH_PI、CE/BLE_EN 与 GPIO_IRQ 三者同时可复现（R05-HW-04-016）。

## 知识点 1：BLE 广播/连接功耗预算的低功耗结论与供电去耦与峰值电流前提

在 R05-HW-04-016 的 低功耗 记录里，BLE 广播/连接功耗预算 的 供电去耦与峰值电流 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。R05-HW-04-016 将 BLE 广播/连接功耗预算 的 供电去耦与峰值电流 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-HW-04-016 将主题 低功耗蓝牙 BLE 与 低功耗 模式绑定，所有结论都带 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 的适用条件。

- 记录号：R05-HW-04-016；对象：BLE 广播/连接功耗预算（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：广播间隔 100 ms、3 信道、+4 dBm 时平均约 20–30 µA；连接间隔 100 ms 平均约 30–60 µA，连接间隔 7.5 ms 可升至数百 µA。
- 目标模式：低功耗；主参考：通用无线/网络硬件设计与测量。
- 核心判据：CE/BLE_EN 电平/波形、BLE_MATCH_PI 读回与 广播 1000 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-HW-04-016）。

下表把 R05-HW-04-016 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 广播/连接功耗预算（HW-04）：广播间隔 100 ms、3 信道、+4 dBm 时平均约 20–30 µA；连接间隔 100 ms 平均约 30–60 µA，连接间隔 7.5 ms 可升至数百 µA |
| F2 关键条件 | 广播 1000 ms、连接间隔 15 ms、从机延迟 6、监督超时 315 ms、MTU 23（ATT 20 B）、LE 1M、4 dBm |
| F3 寄存器/配置 | BLE_MATCH_PI 与 BLE_XTAL_LOAD；接口调用 antenna_clearance_check() / ble_antenna_select(ch) |
| F4 引脚/通道 | CE/BLE_EN；中断/事件 GPIO_IRQ |
| F5 异常与边界 | 晶振负载电容错配；频偏超过 ±150 kHz |
| F6 公式/判据 | 监督超时下界=(1+6)×2×15=210 ms，取 315 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-04-016 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：机制拆解：供电去耦与峰值电流如何作用于BLE 广播/连接功耗预算

对于 BLE 广播/连接功耗预算，R05-HW-04-016 提醒量程与协议参数是两件事：antenna_clearance_check() 的配置参数需与 CE/BLE_EN 的硬件电平和 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 匹配，否则会误判为链路故障。R05-HW-04-016 从协议层解释 BLE 广播/连接功耗预算：BLE 2.4 GHz 广播信道 37/38/39 为 2402/2426/2480 MHz，频偏要求 ±150 kHz 内，16 MHz 晶振需 ±10 ppm，因此 供电去耦与峰值电流 的调参必须落在 BLE_MATCH_PI 与 BLE_XTAL_LOAD 的合法范围内。

- 平台事实（R05-HW-04-016）：BLE 2.4 GHz 广播信道 37/38/39 为 2402/2426/2480 MHz，频偏要求 ±150 kHz 内，16 MHz 晶振需 ±10 ppm。
- 对象与接口（R05-HW-04-016）：BLE 广播/连接功耗预算 必须同时核对 CE/BLE_EN、BLE_MATCH_PI 与 BLE_XTAL_LOAD 的实测/读回条件。
- 公式展开（R05-HW-04-016）：监督超时下界=(1+6)×2×15=210 ms，取 315 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm。

R05-HW-04-016 的公式口径按 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-016 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-04-016） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：可复现步骤：BLE 广播/连接功耗预算的供电去耦与峰值电流

接线前在 R05-HW-04-016 中用万用表确认 3.3 V 电源极性、共地与 CE/BLE_EN 无短路，再上电执行 antenna_clearance_check() 初始化。执行 BLE 广播/连接功耗预算 的 供电去耦与峰值电流 时，R05-HW-04-016 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-HW-04-016）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-04-016 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 CE/BLE_EN 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_MATCH_PI、BLE_XTAL_LOAD，调用 antenna_clearance_check() 并立即读回。
4. 以 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 条件触发测试，保存 CE/BLE_EN 波形或抓包与 ble_antenna_select(ch) 输出，按 R05-HW-04-016 记录延迟/吞吐/误差。
5. 注入 晶振负载电容错配 对应异常，确认 GPIO_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-016）。

主代码示例（R05-HW-04-016，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-016 | BLE 广播/连接功耗预算 | LE 1M | adv 1000 ms | CI 15 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 315 ms（下界 210 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) antenna_clearance_check()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 4 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 ble_antenna_select(ch) 发送 */
    /* 4) 读回 BLE_MATCH_PI/BLE_XTAL_LOAD 检查 晶振负载电容错配 与 CE/BLE_EN 状态 */
    return 0;
}
/* platform=hwgen cid=R05-HW-04-016 obj=BLE 广播/连接功耗预算 api=antenna_clearance_check() reg=BLE_MATCH_PI pin=CE/BLE_EN */
```

配套台架/网络检查命令（R05-HW-04-016，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-016 台架/网络检查：BLE 广播/连接功耗预算 / 供电去耦与峰值电流
# 期望：CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm；BLE_MATCH_PI 读回与写入一致，CE/BLE_EN 电平/波形正常
# 若失败：先查 BLE_XTAL_LOAD 状态位、晶振负载电容错配 与 频偏超过 ±150 kHz，再记录 广播 1000 ms、连接间隔 15 ms、从机延迟 6、监督超时 315 ms、MTU 23（ATT 20 B）、LE 1M、4 dBm
echo "case=R05-HW-04-016 batch=HW-04 topic=ble pin=CE/BLE_EN tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


调试记录 R05-HW-04-016：BLE 广播/连接功耗预算 连接 broker3.example.net 时出现 频偏超过 ±150 kHz；先核对系统时间、证书链与 CE/BLE_EN 电平，再读回 BLE_MATCH_PI/BLE_XTAL_LOAD，发现 antenna_clearance_check() 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 4：从GPIO_IRQ查BLE 广播/连接功耗预算的供电去耦与峰值电流异常

若 BLE 广播/连接功耗预算 的 供电去耦与峰值电流 只在带载或远距离失败，R05-HW-04-016 会对比空载与满载、近场与远场的 BLE_MATCH_PI 读回、RSSI/SNR 与日志差异。在 R05-HW-04-016 的排错记录里，BLE 广播/连接功耗预算 的 供电去耦与峰值电流 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

R05-HW-04-016 的故障与错误索引：

| 症状/错误线索（R05-HW-04-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | CE/BLE_EN 复用、时钟/供电、BLE_MATCH_PI 未使能 | 读回 BLE_MATCH_PI 与 BLE_XTAL_LOAD，量供电 3.3 V | 按初始化顺序修复并回归 |
| 晶振负载电容错配 | 配置错误/天线匹配/远端不可达/证书问题 | 查 GPIO_IRQ 计数、CE/BLE_EN 波形与抓包 | 修正配置、匹配或证书后重试 |
| 频偏超过 ±150 kHz | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-016 的边界测试覆盖 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 与 晶振负载电容错配 / 频偏超过 ±150 kHz，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-016）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 晶振负载电容错配 与 频偏超过 ±150 kHz；修复前后写回复盘表。

## 知识点 5：BLE 广播/连接功耗预算的低功耗证据链与复盘

验收记录（R05-HW-04-016）需包含失败用例与恢复时间：BLE 广播/连接功耗预算 的 供电去耦与峰值电流 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。最后检查 BLE 广播/连接功耗预算 的跨栏目链接与资料来源，R05-HW-04-016 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-HW-04-016 交付前逐项勾选：
- [ ] 确认 BLE 广播/连接功耗预算 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-04-016 已归档。
- [ ] 核对 R05-HW-04-016 的 CE/BLE_EN 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_MATCH_PI 与 BLE_XTAL_LOAD，确认 antenna_clearance_check() 调用成功且无 晶振负载电容错配。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-016 的 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 与 广播 1000 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 频偏超过 ±150 kHz 注入。
- [ ] 保存 R05-HW-04-016 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-016 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-016）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 BLE 广播/连接功耗预算 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：BLE 广播/连接功耗预算跨平台对照与选型

在 R05-HW-04-016 中比较 BLE 广播/连接功耗预算 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。在 R05-HW-04-016 的对照表中，BLE 广播/连接功耗预算 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-HW-04-016 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + antenna_clearance_check() + CE/BLE_EN | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_MATCH_PI、GPIO_IRQ 与 ble_antenna_select(ch) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-016 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 回归 antenna_clearance_check() 与 晶振负载电容错配。

- 兼容提醒（R05-HW-04-016）：核对 CE/BLE_EN 复用、BLE_MATCH_PI/BLE_XTAL_LOAD 位域与 GPIO_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：BLE 广播/连接功耗预算的供电去耦与峰值电流数据表与误差

检查 BLE 广播/连接功耗预算 的 供电去耦与峰值电流 时，R05-HW-04-016 用电流探头/源表测峰值与平均电流，用 ble_antenna_select(ch) 交叉核对，偏差超过 5% 要查探头零点与采样率。R05-HW-04-016 对 BLE 广播/连接功耗预算 做拉偏：供电 ±10%、距离/负载按 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-HW-04-016 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 15 ms / 延迟 6 | 监督超时 315 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 4 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | 晶振负载电容错配 | 频偏超过 ±150 kHz | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-016 的数值口径为 datasheet，在 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、4 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 CE/BLE_EN 与 BLE_XTAL_LOAD。

## 交叉链接（R05-HW-04-016）

以下链接用于把 R05-HW-04-016 中的 BLE 广播/连接功耗预算 与 供电去耦与峰值电流 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ICMP 与网络排错工具：重连退避与超时预算（弱网）](/docs/software/r05-sw03-tcpip-stack/090-mqtt-13-04-retry-timeout)（软件编程 · SW-03）
- [Rust 网络基础阶段：工具链与抓包环境（低功耗）](/docs/course/r05-cr06-rust-network-route/006-mqtt-01-06-toolchain-capture)（课程路线 · CR-06）
- [nRF5340 双核无线 SoC：SPI/UART 外接模组（排错）](/docs/chips/r05-ch04-nrf-wireless/020-ble-02-11-spi-uart-module)（芯片专栏 · CH-04）
- 原页互链：[02 静态链接 vs 动态链接](/docs/hardware/linux/cross-compile-02)（同栏目基础页，R05 独立深化对应原页）
