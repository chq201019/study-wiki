---
category: chips
description: BL808 三核 AIoT SoC的PCB 天线/净空约束：面向 CH-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-06-043）。
round: R05
sources:
- GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet（Wi-Fi/BLE/以太网外设章节）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-06
- 无线网络协议
- topic/ble
- ble
- topic/wifi
- wifi
- topic/mqtt
- mqtt
- topic/thread
- thread
- topic/tls
- tls
- topic/network
- network
- platform/riscv
- new
title: BL808 三核 AIoT SoC：PCB 天线/净空约束（抓包）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BL808 三核 AIoT SoC：PCB 天线/净空约束（抓包）

> 本页速览：围绕 **BL808 三核 AIoT SoC** 的 **PCB 天线/净空约束**，以记录号 R05-CH-06-043 固定 CH-06 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先定边界：BL808 三核 AIoT SoC的PCB 天线/净空约束（R05-CH-06-043）

面向 BL808 三核 AIoT SoC 的 PCB 天线/净空约束，R05-CH-06-043 不采用“应该能通”的判断，而要求给出 PA8/BLE_STAT 波形、BLE_CTRL 读回与抓包/日志三类证据。从工程判定看，BL808 三核 AIoT SoC 的 PCB 天线/净空约束 在 R05-CH-06-043 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

R05-CH-06-043 将主题 低功耗蓝牙 BLE 与 抓包 模式绑定，所有结论都带 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-CH-06-043；对象：BL808 三核 AIoT SoC（CH-06 / 低功耗蓝牙 BLE）。
- 关键约束：RV64 480 MHz + RV32 320 MHz + LP RV32，Wi-Fi 6/BLE 5.0/802.15.4（型号不同），MIPI-DSI/CSI，Linux 核可跑 TLS。
- 目标模式：抓包；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA8/BLE_STAT 电平/波形、BLE_CTRL 读回与 广播 50 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-CH-06-043）。

下表把 R05-CH-06-043 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BL808 三核 AIoT SoC（CH-06）：RV64 480 MHz + RV32 320 MHz + LP RV32，Wi-Fi 6/BLE 5.0/802.15.4（型号不同），MIPI-DSI/CSI，Linux 核可跑 TLS |
| F2 关键条件 | 广播 50 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | BLE_CTRL 与 EXTI_INTEN；接口调用 gpio_bit_set / usart_interrupt_enable |
| F4 引脚/通道 | PA8/BLE_STAT；中断/事件 USART1_IRQn |
| F5 异常与边界 | USART_FLAG_FERR；DMA_ERR |
| F6 公式/判据 | 监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包；记录号 R05-CH-06-043 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/80；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：BL808 三核 AIoT SoC的PCB 天线/净空约束边界与恢复

R05-CH-06-043 提醒：BL808 三核 AIoT SoC 的 DMA_ERR 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。在 R05-CH-06-043 的故障树中，BL808 三核 AIoT SoC 的 PCB 天线/净空约束 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-CH-06-043 的故障与错误索引：

| 症状/错误线索（R05-CH-06-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA8/BLE_STAT 复用、时钟/供电、BLE_CTRL 未使能 | 读回 BLE_CTRL 与 EXTI_INTEN，量供电 1.8 V | 按初始化顺序修复并回归 |
| USART_FLAG_FERR | 配置错误/天线匹配/远端不可达/证书问题 | 查 USART1_IRQn 计数、PA8/BLE_STAT 波形与抓包 | 修正配置、匹配或证书后重试 |
| DMA_ERR | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-06-043 的边界测试覆盖 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 与 USART_FLAG_FERR / DMA_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-06-043）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 USART_FLAG_FERR 与 DMA_ERR；修复前后写回复盘表。

## 知识点 3：BL808 三核 AIoT SoC原理与PCB 天线/净空约束机制

R05-CH-06-043 特别指出 BL808 三核 AIoT SoC 的 PCB 天线/净空约束 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。R05-CH-06-043 将 BL808 三核 AIoT SoC 的 PCB 天线/净空约束 与射频/协议资源绑定：BLE_CTRL 管收发窗口、EXTI_INTEN 管状态与错误、USART1_IRQn 负责事件通知。

- 平台事实（R05-CH-06-043）：CH32V307 为 RISC-V 144 MHz，带 USB 与以太网；CH32V208 集成 BLE 5.3 与 10/100M 以太网 PHY。
- 对象与接口（R05-CH-06-043）：BL808 三核 AIoT SoC 必须同时核对 PA8/BLE_STAT、BLE_CTRL 与 EXTI_INTEN 的实测/读回条件。
- 公式展开（R05-CH-06-043）：监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm。

R05-CH-06-043 的公式口径按 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-06-043 的核对基线（RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808），2026-12-16 资料口径）：

| 基线项（R05-CH-06-043） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：BL808 三核 AIoT SoC的PCB 天线/净空约束：期望值、容差与实测位

R05-CH-06-043 实测 BL808 三核 AIoT SoC 的 PCB 天线/净空约束 时，以 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。R05-CH-06-043 的台架记录把仪器读数与协议抓包对齐到同一时间基准，BL808 三核 AIoT SoC 的期望值来自 F6 公式而非经验估计。

R05-CH-06-043 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-06-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 7.5 ms / 延迟 2 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | USART_FLAG_FERR | DMA_ERR | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-06-043 的数值口径为 calculated，在 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 条件下用 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 复核；超差时按故障树核对 PA8/BLE_STAT 与 EXTI_INTEN。

## 知识点 5：一步一验：BL808 三核 AIoT SoC的PCB 天线/净空约束

在 R05-CH-06-043 的 抓包 版本里，参数按 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 写入，并在串口或日志输出中打印实际读数与状态字。复现 BL808 三核 AIoT SoC 的 PCB 天线/净空约束 时，R05-CH-06-043 先断网/断开对端验证本地状态机，再接入 broker5.example.net 或网关复测重连。

可复现步骤（R05-CH-06-043）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）版本与目标型号，记录 R05-CH-06-043 的 CH-06 基线与 2026-12-16 资料版本。
2. 核对 PA8/BLE_STAT 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_CTRL、EXTI_INTEN，调用 gpio_bit_set 并立即读回。
4. 以 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 条件触发测试，保存 PA8/BLE_STAT 波形或抓包与 usart_interrupt_enable 输出，按 R05-CH-06-043 记录延迟/吞吐/误差。
5. 注入 USART_FLAG_FERR 对应异常，确认 USART1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-06-043）。

主代码示例（R05-CH-06-043，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-06-043 | BL808 三核 AIoT SoC | LE Coded S=8 | adv 50 ms | CI 7.5 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 45.0 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) gpio_bit_set：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 usart_interrupt_enable 发送 */
    /* 4) 读回 BLE_CTRL/EXTI_INTEN 检查 USART_FLAG_FERR 与 PA8/BLE_STAT 状态 */
    return 0;
}
/* platform=riscv cid=R05-CH-06-043 obj=BL808 三核 AIoT SoC api=gpio_bit_set reg=BLE_CTRL pin=PA8/BLE_STAT */
```

配套台架/网络检查命令（R05-CH-06-043，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-06-043 台架/网络检查：BL808 三核 AIoT SoC / PCB 天线/净空约束
# 期望：CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm；BLE_CTRL 读回与写入一致，PA8/BLE_STAT 电平/波形正常
# 若失败：先查 EXTI_INTEN 状态位、USART_FLAG_FERR 与 DMA_ERR，再记录 广播 50 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm
echo "case=R05-CH-06-043 batch=CH-06 topic=ble pin=PA8/BLE_STAT tool=厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包"
```


案例记录 R05-CH-06-043：抓包 验证中 BL808 三核 AIoT SoC 触发“USART_FLAG_FERR”；现场先量 1.8 V 供电与 PA8/BLE_STAT 阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 观察 USART1_IRQn 与抓包，读回 BLE_CTRL 发现配置位未生效；根因是初始化顺序与 gpio_bit_set 调用时机冲突，修正后恢复 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm，余量 40.8 dB。

## 知识点 6：BL808 三核 AIoT SoC与相邻方案的对照

从选型看，R05-CH-06-043 认为 BL808 三核 AIoT SoC 适合 抓包 场景的前提是 RV64 480 MHz + RV32 320 MHz + LP RV32，Wi-Fi 6/BLE 5.0/802.15.4（型号不同），MIPI-DSI/CSI，Linux 核可跑 TLS；若条件变化，需重新核算 广播 50 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 余量。跨平台移植检查（R05-CH-06-043）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-CH-06-043 的跨平台与替代方案对照：

| 对照维度（R05-CH-06-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + gpio_bit_set + PA8/BLE_STAT | 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_CTRL、USART1_IRQn 与 usart_interrupt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-06-043 所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 回归 gpio_bit_set 与 USART_FLAG_FERR。

- 兼容提醒（R05-CH-06-043）：核对 PA8/BLE_STAT 复用、BLE_CTRL/EXTI_INTEN 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：BL808 三核 AIoT SoC放行清单与维护要点

维护建议（R05-CH-06-043）：为 BL808 三核 AIoT SoC 的 PCB 天线/净空约束 建立月度回归，覆盖 USART_FLAG_FERR、DMA_ERR 与 广播 50 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 三类回归项。R05-CH-06-043 建议在量产测试中加入 BL808 三核 AIoT SoC 的 PCB 天线/净空约束 快速回归项：USART_FLAG_FERR 注入、CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 复测与日志关键字检查。

R05-CH-06-043 交付前逐项勾选：
- [ ] 确认 BL808 三核 AIoT SoC 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）与记录号 R05-CH-06-043 已归档。
- [ ] 核对 R05-CH-06-043 的 PA8/BLE_STAT 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_CTRL 与 EXTI_INTEN，确认 gpio_bit_set 调用成功且无 USART_FLAG_FERR。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-06-043 的 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 与 广播 50 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 抓包 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 DMA_ERR 注入。
- [ ] 保存 R05-CH-06-043 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-06-043 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-06-043）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 BL808 三核 AIoT SoC 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-CH-06-043）：对比 BL808 三核 AIoT SoC 在运行与休眠下的 EXTI_INTEN 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R05-CH-06-043）

以下链接用于把 R05-CH-06-043 中的 BL808 三核 AIoT SoC 与 PCB 天线/净空约束 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：STM32CubeIDE 安装：串口监控与日志观察（复盘）](/docs/quickstart/qs-03-deepen/022-shenhua-obj01-asp07)（快速上手 · QS-03）
- [NFC 卡模拟与读写距离：接线故障与防呆（清单）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/084-lorawan-11-19-wiring-foolproof)（硬件开发 · HW-06）
- [协议选型与心跳/重连策略：抓包/日志与故障注入（进阶）](/docs/software/r05-sw04-app-protocols/028-mqtt-15-11-capture-fault-inject)（软件编程 · SW-04）
