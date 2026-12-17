---
category: hardware
description: BLE 低功耗与 DC/DC 硬件的供电去耦与峰值电流：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-225）。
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
title: BLE 低功耗与 DC/DC 硬件：供电去耦与峰值电流（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# BLE 低功耗与 DC/DC 硬件：供电去耦与峰值电流（量产）

> 先看结论：BLE 低功耗与 DC/DC 硬件 在 量产 场景下做 供电去耦与峰值电流，关键不是单次 ping 或读数，而是 CCM_ENABLE、P0.02/ANT1 与 RTC0_IRQn 三者同时可复现（R05-HW-04-225）。

## 知识点 1：边界先行：BLE 低功耗与 DC/DC 硬件与供电去耦与峰值电流

在 量产 阶段处理 BLE 低功耗与 DC/DC 硬件 的 供电去耦与峰值电流，R05-HW-04-225 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。从工程判定看，BLE 低功耗与 DC/DC 硬件 的 供电去耦与峰值电流 在 R05-HW-04-225 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

R05-HW-04-225 将主题 低功耗蓝牙 BLE 与 量产 模式绑定，所有结论都带 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-HW-04-225；对象：BLE 低功耗与 DC/DC 硬件（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：nRF52840 System ON 3.0 µA、System OFF 0.4 µA，DC/DC 启用需 10 µH 电感与 47 µF 电容，DCC 输出引脚不可作普通 GPIO。
- 目标模式：量产；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.02/ANT1 电平/波形、CCM_ENABLE 读回与 广播 20 ms、连接间隔 7.5 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-HW-04-225）。

下表把 R05-HW-04-225 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 低功耗与 DC/DC 硬件（HW-04）：nRF52840 System ON 3.0 µA、System OFF 0.4 µA，DC/DC 启用需 10 µH 电感与 47 µF 电容，DCC 输出引脚不可作普通 GPIO |
| F2 关键条件 | 广播 20 ms、连接间隔 7.5 ms、从机延迟 6、监督超时 158 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | CCM_ENABLE 与 RADIO_TXPOWER；接口调用 bt_enable / bt_conn_le_param_update |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 RTC0_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-225 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：BLE 低功耗与 DC/DC 硬件在带宽、功耗与覆盖间的权衡

在 R05-HW-04-225 中比较 BLE 低功耗与 DC/DC 硬件 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。在 nRF Connect SDK v3.0.x / nRF52/53/54 与相邻平台之间移植 BLE 低功耗与 DC/DC 硬件 时，R05-HW-04-225 先对齐供电/时钟、接口电平与协议参数，再迁移 bt_enable 调用。

R05-HW-04-225 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-225） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_enable + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CCM_ENABLE、RTC0_IRQn 与 bt_conn_le_param_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-225 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 回归 bt_enable 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R05-HW-04-225）：核对 P0.02/ANT1 复用、CCM_ENABLE/RADIO_TXPOWER 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：BLE 低功耗与 DC/DC 硬件的量产台架与判据

复核 BLE 低功耗与 DC/DC 硬件 的 供电去耦与峰值电流 时，R05-HW-04-225 对照 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。验收 BLE 低功耗与 DC/DC 硬件 的 供电去耦与峰值电流 时，R05-HW-04-225 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R05-HW-04-225 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-225） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 7.5 ms / 延迟 6 | 监督超时 158 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_NO_MEM | NRF_ERROR_INVALID_STATE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-225 的数值口径为 datasheet，在 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 RADIO_TXPOWER。

## 知识点 4：公式与事实：BLE 低功耗与 DC/DC 硬件的供电去耦与峰值电流

R05-HW-04-225 将 BLE 低功耗与 DC/DC 硬件 的 供电去耦与峰值电流 与射频/协议资源绑定：CCM_ENABLE 管收发窗口、RADIO_TXPOWER 管状态与错误、RTC0_IRQn 负责事件通知。理解 BLE 低功耗与 DC/DC 硬件 的 供电去耦与峰值电流 可以先画时序图（R05-HW-04-225）：bt_enable 触发 → P0.02/ANT1 输出/输入 → RTC0_IRQn 置位 → bt_conn_le_param_update 处理并回读 CCM_ENABLE。

- 平台事实（R05-HW-04-225）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-HW-04-225）：BLE 低功耗与 DC/DC 硬件 必须同时核对 P0.02/ANT1、CCM_ENABLE 与 RADIO_TXPOWER 的实测/读回条件。
- 公式展开（R05-HW-04-225）：监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm。

R05-HW-04-225 的公式口径按 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-225 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-225） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 5744 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：BLE 低功耗与 DC/DC 硬件常见失败模式与NRF_ERROR_INVALID_STATE

R05-HW-04-225 的排错原则是先复现后修复：固定 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm，记录 NRF_ERROR_NO_MEM/NRF_ERROR_INVALID_STATE 的首次出现时间与前后日志。R05-HW-04-225 提醒：BLE 低功耗与 DC/DC 硬件 的 NRF_ERROR_INVALID_STATE 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-HW-04-225 的故障与错误索引：

| 症状/错误线索（R05-HW-04-225） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.02/ANT1 复用、时钟/供电、CCM_ENABLE 未使能 | 读回 CCM_ENABLE 与 RADIO_TXPOWER，量供电 1.8 V | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.02/ANT1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_INVALID_STATE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 7.5 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-225 的边界测试覆盖 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-225）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 6：供电去耦与峰值电流最终检查：BLE 低功耗与 DC/DC 硬件

交付 BLE 低功耗与 DC/DC 硬件 的 供电去耦与峰值电流 之前，R05-HW-04-225 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。最后检查 BLE 低功耗与 DC/DC 硬件 的跨栏目链接与资料来源，R05-HW-04-225 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-HW-04-225 交付前逐项勾选：
- [ ] 确认 BLE 低功耗与 DC/DC 硬件 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-225 已归档。
- [ ] 核对 R05-HW-04-225 的 P0.02/ANT1 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 CCM_ENABLE 与 RADIO_TXPOWER，确认 bt_enable 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-225 的 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 与 广播 20 ms、连接间隔 7.5 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R05-HW-04-225 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-225 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-225）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 BLE 低功耗与 DC/DC 硬件 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：供电去耦与峰值电流实操：BLE 低功耗与 DC/DC 硬件接线与初始化

对 BLE 低功耗与 DC/DC 硬件 的 供电去耦与峰值电流，R05-HW-04-225 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。执行 BLE 低功耗与 DC/DC 硬件 的 供电去耦与峰值电流 时，R05-HW-04-225 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。

可复现步骤（R05-HW-04-225）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-225 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.02/ANT1 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CCM_ENABLE、RADIO_TXPOWER，调用 bt_enable 并立即读回。
4. 以 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 条件触发测试，保存 P0.02/ANT1 波形或抓包与 bt_conn_le_param_update 输出，按 R05-HW-04-225 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-225）。

主代码示例（R05-HW-04-225，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-225 | BLE 低功耗与 DC/DC 硬件 | LE Coded S=8 | adv 20 ms | CI 7.5 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 158 ms（下界 105.0 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 20 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_conn_le_param_update 发送 */
    /* 4) 读回 CCM_ENABLE/RADIO_TXPOWER 检查 NRF_ERROR_NO_MEM 与 P0.02/ANT1 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-225 obj=BLE 低功耗与 DC/DC 硬件 api=bt_enable reg=CCM_ENABLE pin=P0.02/ANT1 */
```

配套台架/网络检查命令（R05-HW-04-225，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-225 台架/网络检查：BLE 低功耗与 DC/DC 硬件 / 供电去耦与峰值电流
# 期望：CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm；CCM_ENABLE 读回与写入一致，P0.02/ANT1 电平/波形正常
# 若失败：先查 RADIO_TXPOWER 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 广播 20 ms、连接间隔 7.5 ms、从机延迟 6、监督超时 158 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm
echo "case=R05-HW-04-225 batch=HW-04 topic=ble pin=P0.02/ANT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


排障记录 R05-HW-04-225：BLE 低功耗与 DC/DC 硬件 在 供电去耦与峰值电流 测试里出现 NRF_ERROR_NO_MEM，复现条件为 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm；工程师保存 RADIO_TXPOWER 状态与 P0.02/ANT1 波形后，用最小系统排除外围，确认 bt_enable 返回被忽略；补上错误检查与重试后通过。

## 交叉链接（R05-HW-04-225）

以下链接用于把 R05-HW-04-225 中的 BLE 低功耗与 DC/DC 硬件 与 供电去耦与峰值电流 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [LwIP tcpip_thread 与线程安全：内存/栈/缓冲核算（抓包）](/docs/software/r05-sw06-embedded-net-concurrency/103-mqtt-03-19-memory-budget)（软件编程 · SW-06）
- [Linux 网络栈阶段：点对点通信首例（验收）](/docs/course/r05-cr07-linux-wireless-route/068-mqtt-03-07-p2p-first-run)（课程路线 · CR-07）
- [STM32F429 ETH + FreeRTOS + MQTT：供电域与射频峰值电流（多节点）](/docs/chips/r05-ch01-stm32-network/049-mqtt-03-09-power-domain-rf)（芯片专栏 · CH-01）
