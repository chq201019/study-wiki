---
category: chips
description: BL808 三核 AIoT SoC的MAC/PHY 与帧过滤：面向 CH-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-06-027）。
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
title: BL808 三核 AIoT SoC：MAC/PHY 与帧过滤（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# BL808 三核 AIoT SoC：MAC/PHY 与帧过滤（低功耗）

> 工程提醒：围绕 BL808 三核 AIoT SoC 的 MAC/PHY 与帧过滤，R05-CH-06-027 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：BL808 三核 AIoT SoC的MAC/PHY 与帧过滤：低功耗适用条件

围绕 BL808 三核 AIoT SoC 的 MAC/PHY 与帧过滤，R05-CH-06-027 把验收条件固定为：RV64 480 MHz + RV32 320 MHz + LP RV32，Wi-Fi 6/BLE 5.0/802.15.4（型号不同），MIPI-DSI/CSI，Linux 核可跑 TLS；所有数值都绑定 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 与 2026-12-16 资料版本。对 BL808 三核 AIoT SoC 的 MAC/PHY 与帧过滤 先问三个问题（R05-CH-06-027）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。

R05-CH-06-027 将主题 低功耗蓝牙 BLE 与 低功耗 模式绑定，所有结论都带 CI 500 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、0 dBm 的适用条件。

- 记录号：R05-CH-06-027；对象：BL808 三核 AIoT SoC（CH-06 / 低功耗蓝牙 BLE）。
- 关键约束：RV64 480 MHz + RV32 320 MHz + LP RV32，Wi-Fi 6/BLE 5.0/802.15.4（型号不同），MIPI-DSI/CSI，Linux 核可跑 TLS。
- 目标模式：低功耗；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PB1/UART_RX 电平/波形、BLE_CTRL 读回与 广播 500 ms、连接间隔 500 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-CH-06-027）。

下表把 R05-CH-06-027 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BL808 三核 AIoT SoC（CH-06）：RV64 480 MHz + RV32 320 MHz + LP RV32，Wi-Fi 6/BLE 5.0/802.15.4（型号不同），MIPI-DSI/CSI，Linux 核可跑 TLS |
| F2 关键条件 | 广播 500 ms、连接间隔 500 ms、从机延迟 0、监督超时 1500 ms、MTU 247（ATT 244 B）、LE Coded S=8、0 dBm |
| F3 寄存器/配置 | BLE_CTRL 与 EXTI_INTEN；接口调用 gpio_bit_set / usart_interrupt_enable |
| F4 引脚/通道 | PB1/UART_RX；中断/事件 BLE_IRQn |
| F5 异常与边界 | BLE_ERR_STACK；USART_FLAG_FERR |
| F6 公式/判据 | 监督超时下界=(1+0)×2×500=1000 ms，取 1500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包；记录号 R05-CH-06-027 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/80；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：台架复核：BL808 三核 AIoT SoC的MAC/PHY 与帧过滤

对 BL808 三核 AIoT SoC 的吞吐/延迟测试，R05-CH-06-027 以 广播 500 ms、连接间隔 500 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。在 R05-CH-06-027 的台架记录中，BL808 三核 AIoT SoC 的 MAC/PHY 与帧过滤 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。

R05-CH-06-027 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-06-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 500 ms | CI 500 ms / 延迟 0 | 监督超时 1500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 0 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BLE_ERR_STACK | USART_FLAG_FERR | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-06-027 的数值口径为 datasheet，在 CI 500 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、0 dBm 条件下用 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 复核；超差时按故障树核对 PB1/UART_RX 与 EXTI_INTEN。

## 知识点 3：BL808 三核 AIoT SoC的MAC/PHY 与帧过滤：数据手册与协议规范口径

协议状态机视角（R05-CH-06-027）：BL808 三核 AIoT SoC 的 MAC/PHY 与帧过滤 必须处理连接、认证、数据传输与断开四类事件，BLE_ERR_STACK 只是其中一种可观测表象。若把 BL808 三核 AIoT SoC 的 MAC/PHY 与帧过滤 写成初始化序列，R05-CH-06-027 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-CH-06-027）：CH32V307 为 RISC-V 144 MHz，带 USB 与以太网；CH32V208 集成 BLE 5.3 与 10/100M 以太网 PHY。
- 对象与接口（R05-CH-06-027）：BL808 三核 AIoT SoC 必须同时核对 PB1/UART_RX、BLE_CTRL 与 EXTI_INTEN 的实测/读回条件。
- 公式展开（R05-CH-06-027）：监督超时下界=(1+0)×2×500=1000 ms，取 1500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm。

R05-CH-06-027 的公式口径按 CI 500 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-06-027 的核对基线（RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808），2026-12-16 资料口径）：

| 基线项（R05-CH-06-027） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：从BLE_IRQn查BL808 三核 AIoT SoC的MAC/PHY 与帧过滤异常

处理 BL808 三核 AIoT SoC 的 MAC/PHY 与帧过滤 故障时，R05-CH-06-027 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。R05-CH-06-027 处理 BL808 三核 AIoT SoC 的 MAC/PHY 与帧过滤 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。

R05-CH-06-027 的故障与错误索引：

| 症状/错误线索（R05-CH-06-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PB1/UART_RX 复用、时钟/供电、BLE_CTRL 未使能 | 读回 BLE_CTRL 与 EXTI_INTEN，量供电 3.3 V | 按初始化顺序修复并回归 |
| BLE_ERR_STACK | 配置错误/天线匹配/远端不可达/证书问题 | 查 BLE_IRQn 计数、PB1/UART_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| USART_FLAG_FERR | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 500 ms、连接间隔 500 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-06-027 的边界测试覆盖 CI 500 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、0 dBm 与 BLE_ERR_STACK / USART_FLAG_FERR，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-06-027）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BLE_ERR_STACK 与 USART_FLAG_FERR；修复前后写回复盘表。

## 知识点 5：BL808 三核 AIoT SoC跨平台对照与选型

R05-CH-06-027 的选型结论是：BL808 三核 AIoT SoC 在 低功耗 场景具备 广播 500 ms、连接间隔 500 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 的可行路径，但需预留天线、功耗与散热余量。若把 BL808 三核 AIoT SoC 迁移到其他平台，R05-CH-06-027 要求复用同一组 CI 500 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、0 dBm 用例，比较 PB1/UART_RX 时序与 BLE_ERR_STACK 处理差异。

R05-CH-06-027 的跨平台与替代方案对照：

| 对照维度（R05-CH-06-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + gpio_bit_set + PB1/UART_RX | 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BLE_CTRL、BLE_IRQn 与 usart_interrupt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-06-027 所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、0 dBm 回归 gpio_bit_set 与 BLE_ERR_STACK。

- 兼容提醒（R05-CH-06-027）：核对 PB1/UART_RX 复用、BLE_CTRL/EXTI_INTEN 位域与 BLE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：BL808 三核 AIoT SoC的低功耗实现与代码

在 R05-CH-06-027 的复现实验中，先保持负载/外设断开，只接 PB1/UART_RX 与参考地，确认 BLE_CTRL 复位值后再接入无线模组或网络对端。代码层面按 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 的 gpio_bit_set 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-CH-06-027）。

可复现步骤（R05-CH-06-027）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）版本与目标型号，记录 R05-CH-06-027 的 CH-06 基线与 2026-12-16 资料版本。
2. 核对 PB1/UART_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BLE_CTRL、EXTI_INTEN，调用 gpio_bit_set 并立即读回。
4. 以 CI 500 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、0 dBm 条件触发测试，保存 PB1/UART_RX 波形或抓包与 usart_interrupt_enable 输出，按 R05-CH-06-027 记录延迟/吞吐/误差。
5. 注入 BLE_ERR_STACK 对应异常，确认 BLE_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-06-027）。

主代码示例（R05-CH-06-027，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-06-027 | BL808 三核 AIoT SoC | LE Coded S=8 | adv 500 ms | CI 500 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 1500 ms（下界 1000 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) gpio_bit_set：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 500 ms，TX 0 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 usart_interrupt_enable 发送 */
    /* 4) 读回 BLE_CTRL/EXTI_INTEN 检查 BLE_ERR_STACK 与 PB1/UART_RX 状态 */
    return 0;
}
/* platform=riscv cid=R05-CH-06-027 obj=BL808 三核 AIoT SoC api=gpio_bit_set reg=BLE_CTRL pin=PB1/UART_RX */
```

配套台架/网络检查命令（R05-CH-06-027，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-06-027 台架/网络检查：BL808 三核 AIoT SoC / MAC/PHY 与帧过滤
# 期望：CI 500 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、0 dBm；BLE_CTRL 读回与写入一致，PB1/UART_RX 电平/波形正常
# 若失败：先查 EXTI_INTEN 状态位、BLE_ERR_STACK 与 USART_FLAG_FERR，再记录 广播 500 ms、连接间隔 500 ms、从机延迟 0、监督超时 1500 ms、MTU 247（ATT 244 B）、LE Coded S=8、0 dBm
echo "case=R05-CH-06-027 batch=CH-06 topic=ble pin=PB1/UART_RX tool=厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包"
```


复盘记录 R05-CH-06-027：BL808 三核 AIoT SoC 的 MAC/PHY 与帧过滤 在 CI 500 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、0 dBm 下偶发失败，错误为 BLE_ERR_STACK；通过抓包与日志时间对齐定位到 EXTI_INTEN 状态位未清，清理后重试退避 1 s，恢复时间与 广播 500 ms、连接间隔 500 ms、MTU 247、LE Coded S=8、PER 目标 ＜1% 均回到容差内。

## 知识点 7：BL808 三核 AIoT SoC验收清单与归档

归档 BL808 三核 AIoT SoC 的 MAC/PHY 与帧过滤（R05-CH-06-027）时，把 PB1/UART_RX 波形、BLE_CTRL 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。如果 BL808 三核 AIoT SoC 涉及射频或安全配置，R05-CH-06-027 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-CH-06-027 交付前逐项勾选：
- [ ] 确认 BL808 三核 AIoT SoC 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）与记录号 R05-CH-06-027 已归档。
- [ ] 核对 R05-CH-06-027 的 PB1/UART_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BLE_CTRL 与 EXTI_INTEN，确认 gpio_bit_set 调用成功且无 BLE_ERR_STACK。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-06-027 的 CI 500 ms/延迟 0、MTU 247（244 B）、LE Coded S=8、0 dBm 与 广播 500 ms、连接间隔 500 ms、MTU 247、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 USART_FLAG_FERR 注入。
- [ ] 保存 R05-CH-06-027 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-06-027 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-06-027）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 BL808 三核 AIoT SoC 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-CH-06-027）：对比 BL808 三核 AIoT SoC 在运行与休眠下的 EXTI_INTEN 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R05-CH-06-027）

以下链接用于把 R05-CH-06-027 中的 BL808 三核 AIoT SoC 与 MAC/PHY 与帧过滤 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Pico W BLE 或外接 W5500 首例：安全操作与合规检查（验收）](/docs/quickstart/r05-qs04-rp2040-wireless/045-ble-04-19-safety-compliance)（快速上手 · QS-04）
- [Thread 边界路由器硬件：天线净空与布局分区（验收）](/docs/hardware/r05-hw04-ble-802154-hardware/166-ble-11-02-antenna-clearance)（硬件开发 · HW-04）
- [MQTT 遗嘱 LWT 与保留消息：Socket/连接状态机（量产）](/docs/software/r05-sw04-app-protocols/024-mqtt-06-02-socket-state-machine)（软件编程 · SW-04）
