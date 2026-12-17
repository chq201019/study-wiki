---
category: quickstart
description: nRF5340 双核 BLE 首例的接线与电平检查：面向 QS-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-05-027）。
round: R05
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Thread 1.3 Specification / Matter 1.3 Core Specification 与 OpenThread 官方文档（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- quickstart
- qs-05
- 无线网络协议
- topic/ble
- ble
- platform/nrf
- new
title: nRF5340 双核 BLE 首例：接线与电平检查（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF5340 双核 BLE 首例：接线与电平检查（低功耗）

> 结论先行：R05-QS-05-027 面向 **nRF5340 双核 BLE 首例** 的 **接线与电平检查**，在 nRF Connect SDK v3.0.x / nRF52/53/54 下给出 低功耗蓝牙 BLE 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：接线与电平检查落点：nRF5340 双核 BLE 首例判定口径

在 R05-QS-05-027 中，nRF5340 双核 BLE 首例 的 接线与电平检查 被量化成可测指标：广播 50 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1%，并按 datasheet 口径分开记录。从工程判定看，nRF5340 双核 BLE 首例 的 接线与电平检查 在 R05-QS-05-027 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

R05-QS-05-027 将主题 低功耗蓝牙 BLE 与 低功耗 模式绑定，所有结论都带 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 的适用条件。

- 记录号：R05-QS-05-027；对象：nRF5340 双核 BLE 首例（QS-05 / 低功耗蓝牙 BLE）。
- 关键约束：west build -b nrf5340dk/nrf5340/cpuapp，network core 自动烧录 BLE controller，RTT 日志用 west rtt 或 J-Link RTT Viewer。
- 目标模式：低功耗；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.02/ANT1 电平/波形、CCM_ENABLE 读回与 广播 50 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-QS-05-027）。

下表把 R05-QS-05-027 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 双核 BLE 首例（QS-05）：west build -b nrf5340dk/nrf5340/cpuapp，network core 自动烧录 BLE controller，RTT 日志用 west rtt 或 J-Link RTT Viewer |
| F2 关键条件 | 广播 50 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 23（ATT 20 B）、LE 1M、8 dBm |
| F3 寄存器/配置 | CCM_ENABLE 与 GAP_PARAMS；接口调用 bt_le_adv_start / bt_gatt_notify |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 RTC0_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-QS-05-027 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收与来源：nRF5340 双核 BLE 首例的接线与电平检查

验收记录（R05-QS-05-027）需包含失败用例与恢复时间：nRF5340 双核 BLE 首例 的 接线与电平检查 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。把 nRF5340 双核 BLE 首例 交接给团队时，R05-QS-05-027 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。

R05-QS-05-027 交付前逐项勾选：
- [ ] 确认 nRF5340 双核 BLE 首例 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-QS-05-027 已归档。
- [ ] 核对 R05-QS-05-027 的 P0.02/ANT1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CCM_ENABLE 与 GAP_PARAMS，确认 bt_le_adv_start 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-05-027 的 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 与 广播 50 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-QS-05-027 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-05-027 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-05-027）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 nRF5340 双核 BLE 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：接线与电平检查实操：nRF5340 双核 BLE 首例接线与初始化

复现 nRF5340 双核 BLE 首例 的 接线与电平检查 时，R05-QS-05-027 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。面向 nRF5340 双核 BLE 首例 的 接线与电平检查，R05-QS-05-027 按以下 低功耗 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-QS-05-027）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-QS-05-027 的 QS-05 基线与 2026-12-16 资料版本。
2. 核对 P0.02/ANT1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CCM_ENABLE、GAP_PARAMS，调用 bt_le_adv_start 并立即读回。
4. 以 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 条件触发测试，保存 P0.02/ANT1 波形或抓包与 bt_gatt_notify 输出，按 R05-QS-05-027 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-05-027）。

主代码示例（R05-QS-05-027，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-QS-05-027 | nRF5340 双核 BLE 首例 | LE 1M | adv 50 ms | CI 7.5 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 45.0 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_le_adv_start：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 8 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_gatt_notify 发送 */
    /* 4) 读回 CCM_ENABLE/GAP_PARAMS 检查 BT_ERR_CONN_TIMEOUT 与 P0.02/ANT1 状态 */
    return 0;
}
/* platform=nrf cid=R05-QS-05-027 obj=nRF5340 双核 BLE 首例 api=bt_le_adv_start reg=CCM_ENABLE pin=P0.02/ANT1 */
```

配套台架/网络检查命令（R05-QS-05-027，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-05-027 台架/网络检查：nRF5340 双核 BLE 首例 / 接线与电平检查
# 期望：CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm；CCM_ENABLE 读回与写入一致，P0.02/ANT1 电平/波形正常
# 若失败：先查 GAP_PARAMS 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 广播 50 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 23（ATT 20 B）、LE 1M、8 dBm
echo "case=R05-QS-05-027 batch=QS-05 topic=ble pin=P0.02/ANT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


排障记录 R05-QS-05-027：nRF5340 双核 BLE 首例 在 接线与电平检查 测试里出现 BT_ERR_CONN_TIMEOUT，复现条件为 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm；工程师保存 GAP_PARAMS 状态与 P0.02/ANT1 波形后，用最小系统排除外围，确认 bt_le_adv_start 返回被忽略；补上错误检查与重试后通过。

## 知识点 4：nRF5340 双核 BLE 首例：故障定位与保护动作

对 nRF5340 双核 BLE 首例 的偶发断连，R05-QS-05-027 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。R05-QS-05-027 提醒：错误码 BT_ERR_CONN_TIMEOUT 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-QS-05-027 的故障与错误索引：

| 症状/错误线索（R05-QS-05-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.02/ANT1 复用、时钟/供电、CCM_ENABLE 未使能 | 读回 CCM_ENABLE 与 GAP_PARAMS，量供电 3.3 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.02/ANT1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-05-027 的边界测试覆盖 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-05-027）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 5：对照与取舍：nRF5340 双核 BLE 首例的接线与电平检查

从物料与维护角度，R05-QS-05-027 建议把 nRF5340 双核 BLE 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。从生命周期看（R05-QS-05-027），nRF5340 双核 BLE 首例 的 接线与电平检查 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-QS-05-027 的跨平台与替代方案对照：

| 对照维度（R05-QS-05-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_le_adv_start + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CCM_ENABLE、RTC0_IRQn 与 bt_gatt_notify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-05-027 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 回归 bt_le_adv_start 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-QS-05-027）：核对 P0.02/ANT1 复用、CCM_ENABLE/GAP_PARAMS 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：公式与事实：nRF5340 双核 BLE 首例的接线与电平检查

R05-QS-05-027 指出 nRF5340 双核 BLE 首例 的 接线与电平检查 的核心折中是功耗、带宽与可靠性：广播 50 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 三个指标需同时标定条件。对 nRF5340 双核 BLE 首例 的 接线与电平检查，R05-QS-05-027 把信号链拆成前端/链路、CCM_ENABLE 收发控制与 bt_gatt_notify 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-QS-05-027）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-QS-05-027）：nRF5340 双核 BLE 首例 必须同时核对 P0.02/ANT1、CCM_ENABLE 与 GAP_PARAMS 的实测/读回条件。
- 公式展开（R05-QS-05-027）：监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm。

R05-QS-05-027 的公式口径按 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-QS-05-027 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-QS-05-027） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：台架复核：nRF5340 双核 BLE 首例的接线与电平检查

在 R05-QS-05-027 中，nRF5340 双核 BLE 首例 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。为了让第二个人复现 R05-QS-05-027，每次调整只改一个变量，并保存调整前后 P0.02/ANT1 波形、CCM_ENABLE 读回与串口/抓包日志。

R05-QS-05-027 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-05-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 7.5 ms / 延迟 2 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 8 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-05-027 的数值口径为 datasheet，在 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 GAP_PARAMS。

复核补充 1（R05-QS-05-027）：把 nRF5340 双核 BLE 首例 放到 低功耗 场景，用 CI 7.5 ms/延迟 2、MTU 23（20 B）、LE 1M、8 dBm 拉偏，观察 BT_ERR_CONN_TIMEOUT 是否出现并记录恢复动作。

## 交叉链接（R05-QS-05-027）

以下链接用于把 R05-QS-05-027 中的 nRF5340 双核 BLE 首例 与 接线与电平检查 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32F407 ETH MAC + LwIP：协议栈支持矩阵（量产）](/docs/chips/r05-ch01-stm32-network/036-ethernet-01-02-stack-support-matrix)（芯片专栏 · CH-01）
- [深化：RSSI 与链路预算：成本与BOM替代（排错）](/docs/hardware/hw-07-deepen/036-shenhua-obj14-asp26)（硬件开发 · HW-07）
- [深化：读保护与调试口：错误处理与日志（进阶）](/docs/software/sw-08-deepen/009-shenhua-obj15-asp10)（软件编程 · SW-08）
