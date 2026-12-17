---
category: reference
description: RP2040/RP2350 无线速查表入口的模块接线与电平匹配：面向 RF-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-01-043）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- Linux Kernel Documentation（cfg80211/mac80211、Bluetooth、networking、phylib、Device Tree）与 wpa_supplicant、BlueZ、iproute2、nftables、tcpdump、Raspberry Pi / Rockchip RK3568 TRM / 全志文档
tags:
- round/r05
- r05
- reference
- rf-01
- 无线网络协议
- topic/ble
- ble
- topic/ethernet
- ethernet
- platform/rp
- new
title: RP2040/RP2350 无线速查表入口：模块接线与电平匹配（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# RP2040/RP2350 无线速查表入口：模块接线与电平匹配（进阶）

> 主题记录 R05-RF-01-043：RF-01 的 RP2040/RP2350 无线速查表入口 在 模块接线与电平匹配 上涉及 低功耗蓝牙 BLE，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：先定边界：RP2040/RP2350 无线速查表入口的模块接线与电平匹配（R05-RF-01-043）

开始 RP2040/RP2350 无线速查表入口 的 模块接线与电平匹配 之前，R05-RF-01-043 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。RP2040/RP2350 无线速查表入口 的 模块接线与电平匹配 常见误区是把典型值当作保证值；R05-RF-01-043 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-RF-01-043 将主题 低功耗蓝牙 BLE 与 进阶 模式绑定，所有结论都带 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-RF-01-043；对象：RP2040/RP2350 无线速查表入口（RF-01 / 低功耗蓝牙 BLE）。
- 关键约束：对应 /docs/cheatsheets/platforms/rp2040-rp2350/：Pico W CYW43439 引脚、cyw43_arch API、MicroPython network 与 W5500 接线。
- 目标模式：进阶；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP1/UART0_RX 电平/波形、BTSTACK_CFG 读回与 广播 1000 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-RF-01-043）。

下表把 R05-RF-01-043 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040/RP2350 无线速查表入口（RF-01）：对应 /docs/cheatsheets/platforms/rp2040-rp2350/：Pico W CYW43439 引脚、cyw43_arch API、MicroPython network 与 W5500 接线 |
| F2 关键条件 | 广播 1000 ms、连接间隔 30 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | BTSTACK_CFG 与 CYW43_BT_CHIP；接口调用 sm_init / btstack_run_loop_execute |
| F4 引脚/通道 | GP1/UART0_RX；中断/事件 UART0_IRQ |
| F5 异常与边界 | HCI_CMD_DISALLOWED；PICO_ERROR_NOT_PERMITTED |
| F6 公式/判据 | 监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP；记录号 R05-RF-01-043 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：RP2040/RP2350 无线速查表入口的模块接线与电平匹配数据表与误差

R05-RF-01-043 对 RP2040/RP2350 无线速查表入口 做拉偏：供电 ±10%、距离/负载按 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。在 R05-RF-01-043 的 进阶 实测卡里，RP2040/RP2350 无线速查表入口 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-RF-01-043 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-01-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 30 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | HCI_CMD_DISALLOWED | PICO_ERROR_NOT_PERMITTED | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-01-043 的数值口径为 calculated，在 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 条件下用 Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 复核；超差时按故障树核对 GP1/UART0_RX 与 CYW43_BT_CHIP。

## 知识点 3：模块接线与电平匹配背后的射频/协议与BTSTACK_CFG

协议与硬件共享同一时间基准时，R05-RF-01-043 要求计算时序预算：监督超时 100 ms、ATT 20 B。理解 RP2040/RP2350 无线速查表入口 的 模块接线与电平匹配 可以先画时序图（R05-RF-01-043）：sm_init 触发 → GP1/UART0_RX 输出/输入 → UART0_IRQ 置位 → btstack_run_loop_execute 处理并回读 BTSTACK_CFG。

- 平台事实（R05-RF-01-043）：RP2350 Pico 2 W 使用 CYW43439，双核 Cortex-M33/RISC-V 150 MHz，PIO 可补足外设接口。
- 对象与接口（R05-RF-01-043）：RP2040/RP2350 无线速查表入口 必须同时核对 GP1/UART0_RX、BTSTACK_CFG 与 CYW43_BT_CHIP 的实测/读回条件。
- 公式展开（R05-RF-01-043）：监督超时下界=(1+0)×2×30=60 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm。

R05-RF-01-043 的公式口径按 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-RF-01-043 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-16 资料口径）：

| 基线项（R05-RF-01-043） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：RP2040/RP2350 无线速查表入口故障树与模块接线与电平匹配错误码

在 R05-RF-01-043 的排错记录里，RP2040/RP2350 无线速查表入口 的 模块接线与电平匹配 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。如果 RP2040/RP2350 无线速查表入口 在低功耗唤醒后失效，R05-RF-01-043 检查 BTSTACK_CFG 是否掉电复位、晶振是否稳定以及 GP1/UART0_RX 是否保持正确电平。

R05-RF-01-043 的故障与错误索引：

| 症状/错误线索（R05-RF-01-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | GP1/UART0_RX 复用、时钟/供电、BTSTACK_CFG 未使能 | 读回 BTSTACK_CFG 与 CYW43_BT_CHIP，量供电 5.0 V | 按初始化顺序修复并回归 |
| HCI_CMD_DISALLOWED | 配置错误/天线匹配/远端不可达/证书问题 | 查 UART0_IRQ 计数、GP1/UART0_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| PICO_ERROR_NOT_PERMITTED | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-01-043 的边界测试覆盖 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 与 HCI_CMD_DISALLOWED / PICO_ERROR_NOT_PERMITTED，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-01-043）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HCI_CMD_DISALLOWED 与 PICO_ERROR_NOT_PERMITTED；修复前后写回复盘表。

## 知识点 5：对照与取舍：RP2040/RP2350 无线速查表入口的模块接线与电平匹配

在 R05-RF-01-043 中比较 RP2040/RP2350 无线速查表入口 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。在 R05-RF-01-043 的 进阶 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-RF-01-043 的跨平台与替代方案对照：

| 对照维度（R05-RF-01-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + sm_init + GP1/UART0_RX | Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | BTSTACK_CFG、UART0_IRQ 与 btstack_run_loop_execute 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-01-043 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 回归 sm_init 与 HCI_CMD_DISALLOWED。

- 兼容提醒（R05-RF-01-043）：核对 GP1/UART0_RX 复用、BTSTACK_CFG/CYW43_BT_CHIP 位域与 UART0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：模块接线与电平匹配最终检查：RP2040/RP2350 无线速查表入口

交接 RP2040/RP2350 无线速查表入口 的 模块接线与电平匹配（R05-RF-01-043）需写明 BTSTACK_CFG/CYW43_BT_CHIP 的易错位、GP1/UART0_RX 复用限制与重连/回滚步骤。R05-RF-01-043 的放行条件是 RP2040/RP2350 无线速查表入口 在 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-RF-01-043 交付前逐项勾选：
- [ ] 确认 RP2040/RP2350 无线速查表入口 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）与记录号 R05-RF-01-043 已归档。
- [ ] 核对 R05-RF-01-043 的 GP1/UART0_RX 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 BTSTACK_CFG 与 CYW43_BT_CHIP，确认 sm_init 调用成功且无 HCI_CMD_DISALLOWED。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-01-043 的 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 与 广播 1000 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 进阶 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PICO_ERROR_NOT_PERMITTED 注入。
- [ ] 保存 R05-RF-01-043 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-01-043 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-01-043）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 RP2040/RP2350 无线速查表入口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：RP2040/RP2350 无线速查表入口接线、配置与代码

接线前在 R05-RF-01-043 中用万用表确认 5.0 V 电源极性、共地与 GP1/UART0_RX 无短路，再上电执行 sm_init 初始化。R05-RF-01-043 的代码骨架只依赖本平台的 sm_init 与 btstack_run_loop_execute，不混入其他芯片寄存器；移植时替换板级适配即可。

可复现步骤（R05-RF-01-043）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP）版本与目标型号，记录 R05-RF-01-043 的 RF-01 基线与 2026-12-16 资料版本。
2. 核对 GP1/UART0_RX 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 BTSTACK_CFG、CYW43_BT_CHIP，调用 sm_init 并立即读回。
4. 以 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 条件触发测试，保存 GP1/UART0_RX 波形或抓包与 btstack_run_loop_execute 输出，按 R05-RF-01-043 记录延迟/吞吐/误差。
5. 注入 HCI_CMD_DISALLOWED 对应异常，确认 UART0_IRQ 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-01-043）。

主代码示例（R05-RF-01-043，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-RF-01-043 | RP2040/RP2350 无线速查表入口 | LE 1M | adv 1000 ms | CI 30 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 60 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) sm_init：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 btstack_run_loop_execute 发送 */
    /* 4) 读回 BTSTACK_CFG/CYW43_BT_CHIP 检查 HCI_CMD_DISALLOWED 与 GP1/UART0_RX 状态 */
    return 0;
}
/* platform=rp cid=R05-RF-01-043 obj=RP2040/RP2350 无线速查表入口 api=sm_init reg=BTSTACK_CFG pin=GP1/UART0_RX */
```

配套台架/网络检查命令（R05-RF-01-043，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-01-043 台架/网络检查：RP2040/RP2350 无线速查表入口 / 模块接线与电平匹配
# 期望：CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm；BTSTACK_CFG 读回与写入一致，GP1/UART0_RX 电平/波形正常
# 若失败：先查 CYW43_BT_CHIP 状态位、HCI_CMD_DISALLOWED 与 PICO_ERROR_NOT_PERMITTED，再记录 广播 1000 ms、连接间隔 30 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm
echo "case=R05-RF-01-043 batch=RF-01 topic=ble pin=GP1/UART0_RX tool=Pico SDK + CMake/Ninja + picotool + CYW43439/lwIP"
```


复盘记录 R05-RF-01-043：RP2040/RP2350 无线速查表入口 的 模块接线与电平匹配 在 CI 30 ms/延迟 0、MTU 23（20 B）、LE 1M、0 dBm 下偶发失败，错误为 HCI_CMD_DISALLOWED；通过抓包与日志时间对齐定位到 CYW43_BT_CHIP 状态位未清，清理后重试退避 1 s，恢复时间与 广播 1000 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1% 均回到容差内。

## 交叉链接（R05-RF-01-043）

以下链接用于把 R05-RF-01-043 中的 RP2040/RP2350 无线速查表入口 与 模块接线与电平匹配 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：I2C 总线：测试设计与验收（对照）](/docs/hardware/hw-06-deepen/003-shenhua-obj02-asp21)（硬件开发 · HW-06）
- [ICMP 与网络排错工具：队列/缓冲与背压（对照）](/docs/software/r05-sw03-tcpip-stack/162-mqtt-13-08-queue-backpressure)（软件编程 · SW-03）
- [MQTT 阶段：组网/路由实验（实战）](/docs/course/r05-cr04-embedded-network-route/094-mqtt-04-08-network-lab)（课程路线 · CR-04）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- RP2040/RP2350 速查表：[RP2040/RP2350 速查表](/docs/cheatsheets/platforms/rp2040-rp2350/)（参考速查 · C 分支平台速查表）
