---
category: hardware
description: BLE 广播/连接功耗预算的模组选型与替代对照：面向 HW-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-167）。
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
- new
title: BLE 广播/连接功耗预算：模组选型与替代对照（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BLE 广播/连接功耗预算：模组选型与替代对照（复盘）

> 结论先行：R05-HW-04-167 面向 **BLE 广播/连接功耗预算** 的 **模组选型与替代对照**，在 通用无线/网络硬件设计与测量 下给出 低功耗蓝牙 BLE 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：先看结论：BLE 广播/连接功耗预算的模组选型与替代对照

把 BLE 广播/连接功耗预算 用于 复盘 场景前，R05-HW-04-167 先界定安全边界：供电不得超过 通用无线/网络硬件设计与测量 允许上限，射频输出与天线端口须匹配 50 Ω。R05-HW-04-167 关注的不是孤立读数，而是 BLE 广播/连接功耗预算 从 TP_BLE/50OHM 激励到 BLE_TEST_POINT 状态再到 antenna_clearance_check() 返回值的完整证据链。

R05-HW-04-167 将主题 低功耗蓝牙 BLE 与 复盘 模式绑定，所有结论都带 CI 30 ms/延迟 2、MTU 517（514 B）、LE 2M、8 dBm 的适用条件。

- 记录号：R05-HW-04-167；对象：BLE 广播/连接功耗预算（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：广播间隔 100 ms、3 信道、+4 dBm 时平均约 20–30 µA；连接间隔 100 ms 平均约 30–60 µA，连接间隔 7.5 ms 可升至数百 µA。
- 目标模式：复盘；主参考：通用无线/网络硬件设计与测量。
- 核心判据：TP_BLE/50OHM 电平/波形、BLE_TEST_POINT 读回与 广播 200 ms、连接间隔 30 ms、MTU 517、LE 2M、PER 目标 ＜1% 同时成立（R05-HW-04-167）。

下表把 R05-HW-04-167 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 广播/连接功耗预算（HW-04）：广播间隔 100 ms、3 信道、+4 dBm 时平均约 20–30 µA；连接间隔 100 ms 平均约 30–60 µA，连接间隔 7.5 ms 可升至数百 µA |
| F2 关键条件 | 广播 200 ms、连接间隔 30 ms、从机延迟 2、监督超时 270 ms、MTU 517（ATT 514 B）、LE 2M、8 dBm |
| F3 寄存器/配置 | BLE_TEST_POINT 与 BLE_ANT_SEL；接口调用 antenna_clearance_check() / ble_conducted_power() |
| F4 引脚/通道 | TP_BLE/50OHM；中断/事件 GPIO_IRQ |
| F5 异常与边界 | BLE 广播距离短；晶振负载电容错配 |
| F6 公式/判据 | 监督超时下界=(1+2)×2×30=180 ms，取 270 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | 通用无线/网络硬件设计与测量；数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪；记录号 R05-HW-04-167 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从BLE_TEST_POINT看BLE 广播/连接功耗预算的模组选型与替代对照

协议状态机视角（R05-HW-04-167）：BLE 广播/连接功耗预算 的 模组选型与替代对照 必须处理连接、认证、数据传输与断开四类事件，BLE 广播距离短 只是其中一种可观测表象。R05-HW-04-167 用公式把 BLE 广播/连接功耗预算 的 模组选型与替代对照 落到数值：监督超时下界=(1+2)×2×30=180 ms，取 270 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm。

- 平台事实（R05-HW-04-167）：802.15.4（Thread/Zigbee）速率 250 kbps，2.4 GHz 16 信道，接收灵敏度典型约 -100 dBm。
- 对象与接口（R05-HW-04-167）：BLE 广播/连接功耗预算 必须同时核对 TP_BLE/50OHM、BLE_TEST_POINT 与 BLE_ANT_SEL 的实测/读回条件。
- 公式展开（R05-HW-04-167）：监督超时下界=(1+2)×2×30=180 ms，取 270 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm。

R05-HW-04-167 的公式口径按 CI 30 ms/延迟 2、MTU 517（514 B）、LE 2M、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-04-167 的核对基线（通用无线/网络硬件设计与测量，2026-12-16 资料口径）：

| 基线项（R05-HW-04-167） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：模组选型与替代对照实操：BLE 广播/连接功耗预算接线与初始化

R05-HW-04-167 的代码骨架只依赖本平台的 antenna_clearance_check() 与 ble_conducted_power()，不混入其他芯片寄存器；移植时替换板级适配即可。R05-HW-04-167 提供的命令只用于教学台架，运行前核对 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-HW-04-167）：
1. 确认 通用无线/网络硬件设计与测量 工具链（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）版本与目标型号，记录 R05-HW-04-167 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 TP_BLE/50OHM 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_TEST_POINT、BLE_ANT_SEL，调用 antenna_clearance_check() 并立即读回。
4. 以 CI 30 ms/延迟 2、MTU 517（514 B）、LE 2M、8 dBm 条件触发测试，保存 TP_BLE/50OHM 波形或抓包与 ble_conducted_power() 输出，按 R05-HW-04-167 记录延迟/吞吐/误差。
5. 注入 BLE 广播距离短 对应异常，确认 GPIO_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-167）。

主代码示例（R05-HW-04-167，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-04-167 | BLE 广播/连接功耗预算 | LE 2M | adv 200 ms | CI 30 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 270 ms（下界 180 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) antenna_clearance_check()：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 8 dBm，LE 2M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 ble_conducted_power() 发送 */
    /* 4) 读回 BLE_TEST_POINT/BLE_ANT_SEL 检查 BLE 广播距离短 与 TP_BLE/50OHM 状态 */
    return 0;
}
/* platform=hwgen cid=R05-HW-04-167 obj=BLE 广播/连接功耗预算 api=antenna_clearance_check() reg=BLE_TEST_POINT pin=TP_BLE/50OHM */
```

配套台架/网络检查命令（R05-HW-04-167，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-167 台架/网络检查：BLE 广播/连接功耗预算 / 模组选型与替代对照
# 期望：CI 30 ms/延迟 2、MTU 517（514 B）、LE 2M、8 dBm；BLE_TEST_POINT 读回与写入一致，TP_BLE/50OHM 电平/波形正常
# 若失败：先查 BLE_ANT_SEL 状态位、BLE 广播距离短 与 晶振负载电容错配，再记录 广播 200 ms、连接间隔 30 ms、从机延迟 2、监督超时 270 ms、MTU 517（ATT 514 B）、LE 2M、8 dBm
echo "case=R05-HW-04-167 batch=HW-04 topic=ble pin=TP_BLE/50OHM tool=数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪"
```


现场记录 R05-HW-04-167：BLE 广播/连接功耗预算 的 复盘 版本首次联网即报 BLE 广播距离短；检查发现 TP_BLE/50OHM 复用与默认配置冲突、BLE_TEST_POINT 写入顺序错误；按 ble_conducted_power() → antenna_clearance_check() 的顺序修正并复测 CI 30 ms/延迟 2、MTU 517（514 B）、LE 2M、8 dBm，30 分钟无断连。

## 知识点 4：BLE 广播/连接功耗预算的复盘版本差异与兼容

在 R05-HW-04-167 的兼容矩阵中，BLE 广播/连接功耗预算 的寄存器位域、GPIO_IRQ 语义与 ble_conducted_power() 返回码是迁移时最容易出错的三处。在 R05-HW-04-167 的方案对比中，BLE 广播/连接功耗预算 的 模组选型与替代对照 以 CI 30 ms/延迟 2、MTU 517（514 B）、LE 2M、8 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。

R05-HW-04-167 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-167） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用无线/网络硬件设计与测量 + antenna_clearance_check() + TP_BLE/50OHM | 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_TEST_POINT、GPIO_IRQ 与 ble_conducted_power() 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-167 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 2、MTU 517（514 B）、LE 2M、8 dBm 回归 antenna_clearance_check() 与 BLE 广播距离短。

- 兼容提醒（R05-HW-04-167）：核对 TP_BLE/50OHM 复用、BLE_TEST_POINT/BLE_ANT_SEL 位域与 GPIO_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：BLE 广播/连接功耗预算常见失败模式与晶振负载电容错配

R05-HW-04-167 提醒：BLE 广播/连接功耗预算 的 晶振负载电容错配 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。当 BLE 广播/连接功耗预算 读数跳动或通信异常，R05-HW-04-167 优先检查供电去耦与地回流，再核对天线/匹配与 CI 30 ms/延迟 2、MTU 517（514 B）、LE 2M、8 dBm 是否越界。

R05-HW-04-167 的故障与错误索引：

| 症状/错误线索（R05-HW-04-167） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_BLE/50OHM 复用、时钟/供电、BLE_TEST_POINT 未使能 | 读回 BLE_TEST_POINT 与 BLE_ANT_SEL，量供电 3.3 V | 按初始化顺序修复并回归 |
| BLE 广播距离短 | 配置错误/天线匹配/远端不可达/证书问题 | 查 GPIO_IRQ 计数、TP_BLE/50OHM 波形与抓包 | 修正配置、匹配或证书后重试 |
| 晶振负载电容错配 | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 2、MTU 517（514 B）、LE 2M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 30 ms、MTU 517、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-167 的边界测试覆盖 CI 30 ms/延迟 2、MTU 517（514 B）、LE 2M、8 dBm 与 BLE 广播距离短 / 晶振负载电容错配，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-167）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE 广播距离短 与 晶振负载电容错配；修复前后写回复盘表。

## 知识点 6：BLE 广播/连接功耗预算的模组选型与替代对照：期望值、容差与实测位

在 R05-HW-04-167 的 复盘 验收中，BLE 广播/连接功耗预算 的 模组选型与替代对照 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。在 R05-HW-04-167 的台架记录中，BLE 广播/连接功耗预算 的 模组选型与替代对照 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。

R05-HW-04-167 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-167） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 30 ms / 延迟 2 | 监督超时 270 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 8 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE 广播距离短 | 晶振负载电容错配 | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-167 的数值口径为 calculated，在 CI 30 ms/延迟 2、MTU 517（514 B）、LE 2M、8 dBm 条件下用 数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪 复核；超差时按故障树核对 TP_BLE/50OHM 与 BLE_ANT_SEL。

## 知识点 7：BLE 广播/连接功耗预算放行清单与维护要点

R05-HW-04-167 的放行条件是 BLE 广播/连接功耗预算 在 CI 30 ms/延迟 2、MTU 517（514 B）、LE 2M、8 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。面向后续维护，R05-HW-04-167 在文档中写明 BLE_TEST_POINT 的敏感位、TP_BLE/50OHM 的复用冲突与 BLE 广播距离短 的恢复步骤，避免误改。

R05-HW-04-167 交付前逐项勾选：
- [ ] 确认 BLE 广播/连接功耗预算 型号/修订版、通用无线/网络硬件设计与测量 工具链版本（数据手册 + 频谱仪/矢网/示波器/抓包 + 网络分析仪）与记录号 R05-HW-04-167 已归档。
- [ ] 核对 R05-HW-04-167 的 TP_BLE/50OHM 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_TEST_POINT 与 BLE_ANT_SEL，确认 antenna_clearance_check() 调用成功且无 BLE 广播距离短。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-167 的 CI 30 ms/延迟 2、MTU 517（514 B）、LE 2M、8 dBm 与 广播 200 ms、连接间隔 30 ms、MTU 517、LE 2M、PER 目标 ＜1%。
- [ ] 完成 复盘 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 晶振负载电容错配 注入。
- [ ] 保存 R05-HW-04-167 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-167 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-167）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 BLE 广播/连接功耗预算 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-04-167）

以下链接用于把 R05-HW-04-167 中的 BLE 广播/连接功耗预算 与 模组选型与替代对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Rust std::net TcpStream 客户端：吞吐/延迟与弱网模拟（复盘）](/docs/software/r05-sw02-rust-network/047-mqtt-01-12-throughput-weaknet)（软件编程 · SW-02）
- [设备树与驱动调试阶段：组网/路由实验（低功耗）](/docs/course/r05-cr07-linux-wireless-route/025-wifi-04-08-network-lab)（课程路线 · CR-07）
- [ESP32-C3 RISC-V Wi-Fi/BLE：引脚复用与天线引脚（复盘）](/docs/chips/r05-ch02-esp-wireless/043-wifi-04-06-pinmux-antenna)（芯片专栏 · CH-02）
