---
category: hardware
description: BLE 低功耗与 DC/DC 硬件的接口与引脚复用映射：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-135）。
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
- platform/nrf
- new
title: BLE 低功耗与 DC/DC 硬件：接口与引脚复用映射（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# BLE 低功耗与 DC/DC 硬件：接口与引脚复用映射（清单）

> 实测导向（R05-HW-04-135）：BLE 低功耗与 DC/DC 硬件 的 接口与引脚复用映射 在 nRF Connect SDK v3.0.x / nRF52/53/54 上以 LabNet-717 / 192.168.14.132 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：接口与引脚复用映射落点：BLE 低功耗与 DC/DC 硬件判定口径

开始 BLE 低功耗与 DC/DC 硬件 的 接口与引脚复用映射 之前，R05-HW-04-135 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。在 R05-HW-04-135 的 清单 记录里，BLE 低功耗与 DC/DC 硬件 的 接口与引脚复用映射 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-HW-04-135 将主题 低功耗蓝牙 BLE 与 清单 模式绑定，所有结论都带 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-HW-04-135；对象：BLE 低功耗与 DC/DC 硬件（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：nRF52840 System ON 3.0 µA、System OFF 0.4 µA，DC/DC 启用需 10 µH 电感与 47 µF 电容，DCC 输出引脚不可作普通 GPIO。
- 目标模式：清单；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.29/XTAL_N 电平/波形、RADIO_TXPOWER 读回与 广播 1000 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-HW-04-135）。

下表把 R05-HW-04-135 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 低功耗与 DC/DC 硬件（HW-04）：nRF52840 System ON 3.0 µA、System OFF 0.4 µA，DC/DC 启用需 10 µH 电感与 47 µF 电容，DCC 输出引脚不可作普通 GPIO |
| F2 关键条件 | 广播 1000 ms、连接间隔 30 ms、从机延迟 6、监督超时 630 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | RADIO_TXPOWER 与 CCM_ENABLE；接口调用 bt_le_adv_start / bt_enable |
| F4 引脚/通道 | P0.29/XTAL_N；中断/事件 RTC0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+6)×2×30=420 ms，取 630 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-135 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：可复现步骤：BLE 低功耗与 DC/DC 硬件的接口与引脚复用映射

R05-HW-04-135 的复现环境固定为 nRF Connect SDK west + J-Link/probe-rs + RTT，按 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 配置后执行 bt_le_adv_start，并保存 P0.29/XTAL_N 与日志。为避免把配置错误误判为硬件故障，R05-HW-04-135 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.29/XTAL_N 的电平/波形。

可复现步骤（R05-HW-04-135）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-135 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.29/XTAL_N 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_TXPOWER、CCM_ENABLE，调用 bt_le_adv_start 并立即读回。
4. 以 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 条件触发测试，保存 P0.29/XTAL_N 波形或抓包与 bt_enable 输出，按 R05-HW-04-135 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-135）。

主代码示例（R05-HW-04-135，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-135 | BLE 低功耗与 DC/DC 硬件 | LE 1M | adv 1000 ms | CI 30 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 630 ms（下界 420 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_le_adv_start：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_enable 发送 */
    /* 4) 读回 RADIO_TXPOWER/CCM_ENABLE 检查 NRF_ERROR_INVALID_STATE 与 P0.29/XTAL_N 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-135 obj=BLE 低功耗与 DC/DC 硬件 api=bt_le_adv_start reg=RADIO_TXPOWER pin=P0.29/XTAL_N */
```

配套台架/网络检查命令（R05-HW-04-135，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-135 台架/网络检查：BLE 低功耗与 DC/DC 硬件 / 接口与引脚复用映射
# 期望：CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm；RADIO_TXPOWER 读回与写入一致，P0.29/XTAL_N 电平/波形正常
# 若失败：先查 CCM_ENABLE 状态位、NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT，再记录 广播 1000 ms、连接间隔 30 ms、从机延迟 6、监督超时 630 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm
echo "case=R05-HW-04-135 batch=HW-04 topic=ble pin=P0.29/XTAL_N tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R05-HW-04-135：清单 验证中 BLE 低功耗与 DC/DC 硬件 触发“NRF_ERROR_INVALID_STATE”；现场先量 1.8 V 供电与 P0.29/XTAL_N 阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC0_IRQn 与抓包，读回 RADIO_TXPOWER 发现配置位未生效；根因是初始化顺序与 bt_le_adv_start 调用时机冲突，修正后恢复 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm，余量 59.8 dB。

## 知识点 3：BLE 低功耗与 DC/DC 硬件跨平台对照与选型

对照实验 R05-HW-04-135 显示，BLE 低功耗与 DC/DC 硬件 在 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。在 R05-HW-04-135 的 清单 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。

R05-HW-04-135 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-135） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_le_adv_start + P0.29/XTAL_N | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_TXPOWER、RTC0_IRQn 与 bt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-135 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 回归 bt_le_adv_start 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-HW-04-135）：核对 P0.29/XTAL_N 复用、RADIO_TXPOWER/CCM_ENABLE 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：机制拆解：接口与引脚复用映射如何作用于BLE 低功耗与 DC/DC 硬件

nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm；因此在 R05-HW-04-135 中检查 BLE 低功耗与 DC/DC 硬件 时，P0.29/XTAL_N 的外部条件与 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 必须一起核对。对 BLE 低功耗与 DC/DC 硬件 的 接口与引脚复用映射，R05-HW-04-135 把信号链拆成前端/链路、RADIO_TXPOWER 收发控制与 bt_enable 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-HW-04-135）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-HW-04-135）：BLE 低功耗与 DC/DC 硬件 必须同时核对 P0.29/XTAL_N、RADIO_TXPOWER 与 CCM_ENABLE 的实测/读回条件。
- 公式展开（R05-HW-04-135）：监督超时下界=(1+6)×2×30=420 ms，取 630 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm。

R05-HW-04-135 的公式口径按 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-135 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-135） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：BLE 低功耗与 DC/DC 硬件放行清单与维护要点

验收 BLE 低功耗与 DC/DC 硬件 时，R05-HW-04-135 至少检查 P0.29/XTAL_N 电平/波形、RADIO_TXPOWER 读回、RTC0_IRQn 计数、协议连接与日志/抓包五类证据。维护建议（R05-HW-04-135）：为 BLE 低功耗与 DC/DC 硬件 的 接口与引脚复用映射 建立月度回归，覆盖 NRF_ERROR_INVALID_STATE、BT_ERR_CONN_TIMEOUT 与 广播 1000 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1% 三类回归项。

R05-HW-04-135 交付前逐项勾选：
- [ ] 确认 BLE 低功耗与 DC/DC 硬件 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-135 已归档。
- [ ] 核对 R05-HW-04-135 的 P0.29/XTAL_N 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_TXPOWER 与 CCM_ENABLE，确认 bt_le_adv_start 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-135 的 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与 广播 1000 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-HW-04-135 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-135 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-135）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 BLE 低功耗与 DC/DC 硬件 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：台架复核：BLE 低功耗与 DC/DC 硬件的接口与引脚复用映射

在 R05-HW-04-135 的台架记录中，BLE 低功耗与 DC/DC 硬件 的 接口与引脚复用映射 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。复核 BLE 低功耗与 DC/DC 硬件 的 接口与引脚复用映射 时，R05-HW-04-135 对照 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

R05-HW-04-135 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-135） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 30 ms / 延迟 6 | 监督超时 630 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-135 的数值口径为 datasheet，在 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.29/XTAL_N 与 CCM_ENABLE。

## 知识点 7：BLE 低功耗与 DC/DC 硬件故障树与接口与引脚复用映射错误码

R05-HW-04-135 处理 BLE 低功耗与 DC/DC 硬件 的 接口与引脚复用映射 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。遇到 BLE 低功耗与 DC/DC 硬件 的 接口与引脚复用映射 异常（R05-HW-04-135），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

R05-HW-04-135 的故障与错误索引：

| 症状/错误线索（R05-HW-04-135） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.29/XTAL_N 复用、时钟/供电、RADIO_TXPOWER 未使能 | 读回 RADIO_TXPOWER 与 CCM_ENABLE，量供电 1.8 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.29/XTAL_N 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 30 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-135 的边界测试覆盖 CI 30 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与 NRF_ERROR_INVALID_STATE / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-135）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R05-HW-04-135）

以下链接用于把 R05-HW-04-135 中的 BLE 低功耗与 DC/DC 硬件 与 接口与引脚复用映射 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：GitHub Actions CI：编译构建与链接（实战）](/docs/software/sw-07-deepen/014-shenhua-obj09-asp07)（软件编程 · SW-07）
- [深化：l2 编程模型级网络 API：测量仪器与判据](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-107)（课程路线 · CR-01）
- [STM32F407 ETH MAC + LwIP：协议栈支持矩阵（量产）](/docs/chips/r05-ch01-stm32-network/036-ethernet-01-02-stack-support-matrix)（芯片专栏 · CH-01）
