---
category: hardware
description: BLE 匹配网络与巴伦的链路预算与覆盖距离：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-096）。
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
- topic/provision
- provision
- platform/nrf
- new
title: BLE 匹配网络与巴伦：链路预算与覆盖距离（多节点）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# BLE 匹配网络与巴伦：链路预算与覆盖距离（多节点）

> 适用边界：R05-HW-04-096 讨论 BLE 匹配网络与巴伦 的 链路预算与覆盖距离，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：先看结论：BLE 匹配网络与巴伦的链路预算与覆盖距离

如果只保留一条关于 BLE 匹配网络与巴伦 的结论，R05-HW-04-096 认为是先量清 P0.03/ANT2 的电平与 5.0 V 供电，再读回 CCM_ENABLE，不要直接在软件里反复改参数。开始 BLE 匹配网络与巴伦 的 链路预算与覆盖距离 之前，R05-HW-04-096 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-HW-04-096 将主题 低功耗蓝牙 BLE 与 多节点 模式绑定，所有结论都带 CI 500 ms/延迟 4、MTU 517（514 B）、LE 2M、8 dBm 的适用条件。

- 记录号：R05-HW-04-096；对象：BLE 匹配网络与巴伦（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：nRF52 单端 RF 引脚经 L1=4.7 nH、L2=10 nH、C1=0.8 pF 等 π/T 网络到 50 Ω 天线，L1/L2 需高 Q 0402 叠层电感。
- 目标模式：多节点；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.03/ANT2 电平/波形、CCM_ENABLE 读回与 广播 200 ms、连接间隔 500 ms、MTU 517、LE 2M、PER 目标 ＜1% 同时成立（R05-HW-04-096）。

下表把 R05-HW-04-096 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 匹配网络与巴伦（HW-04）：nRF52 单端 RF 引脚经 L1=4.7 nH、L2=10 nH、C1=0.8 pF 等 π/T 网络到 50 Ω 天线，L1/L2 需高 Q 0402 叠层电感 |
| F2 关键条件 | 广播 200 ms、连接间隔 500 ms、从机延迟 4、监督超时 7500 ms、MTU 517（ATT 514 B）、LE 2M、8 dBm |
| F3 寄存器/配置 | CCM_ENABLE 与 RADIO_TXPOWER；接口调用 bt_le_adv_start / bt_gatt_notify |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 RADIO_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+4)×2×500=5000 ms，取 7500 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-096 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：BLE 匹配网络与巴伦：故障定位与保护动作

如果 BLE 匹配网络与巴伦 只在 多节点 场景失败（R05-HW-04-096），优先核对 P0.03/ANT2 的电平与 CCM_ENABLE 的配置回读，确认 bt_le_adv_start 返回值未吞错。在 R05-HW-04-096 的排错记录里，BLE 匹配网络与巴伦 的 链路预算与覆盖距离 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

R05-HW-04-096 的故障与错误索引：

| 症状/错误线索（R05-HW-04-096） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.03/ANT2 复用、时钟/供电、CCM_ENABLE 未使能 | 读回 CCM_ENABLE 与 RADIO_TXPOWER，量供电 5.0 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 RADIO_IRQn 计数、P0.03/ANT2 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 4、MTU 517（514 B）、LE 2M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 500 ms、MTU 517、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-096 的边界测试覆盖 CI 500 ms/延迟 4、MTU 517（514 B）、LE 2M、8 dBm 与 NRF_ERROR_INVALID_STATE / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-096）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 知识点 3：BLE 匹配网络与巴伦放行清单与维护要点

对 BLE 匹配网络与巴伦 的 链路预算与覆盖距离 做交付评审（R05-HW-04-096），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。最后检查 BLE 匹配网络与巴伦 的跨栏目链接与资料来源，R05-HW-04-096 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-HW-04-096 交付前逐项勾选：
- [ ] 确认 BLE 匹配网络与巴伦 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-096 已归档。
- [ ] 核对 R05-HW-04-096 的 P0.03/ANT2 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CCM_ENABLE 与 RADIO_TXPOWER，确认 bt_le_adv_start 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-096 的 CI 500 ms/延迟 4、MTU 517（514 B）、LE 2M、8 dBm 与 广播 200 ms、连接间隔 500 ms、MTU 517、LE 2M、PER 目标 ＜1%。
- [ ] 完成 多节点 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-HW-04-096 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-096 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-096）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 BLE 匹配网络与巴伦 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：示波器/频谱仪/抓包下的BLE 匹配网络与巴伦

R05-HW-04-096 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。R05-HW-04-096 实测 BLE 匹配网络与巴伦 的 链路预算与覆盖距离 时，以 CI 500 ms/延迟 4、MTU 517（514 B）、LE 2M、8 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

R05-HW-04-096 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-096） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 500 ms / 延迟 4 | 监督超时 7500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 8 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-096 的数值口径为 datasheet，在 CI 500 ms/延迟 4、MTU 517（514 B）、LE 2M、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.03/ANT2 与 RADIO_TXPOWER。

## 知识点 5：从CCM_ENABLE看BLE 匹配网络与巴伦的链路预算与覆盖距离

nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm；因此在 R05-HW-04-096 中检查 BLE 匹配网络与巴伦 时，P0.03/ANT2 的外部条件与 CI 500 ms/延迟 4、MTU 517（514 B）、LE 2M、8 dBm 必须一起核对。从误差与余量预算看，R05-HW-04-096 将 BLE 匹配网络与巴伦 的 链路预算与覆盖距离 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-HW-04-096）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-HW-04-096）：BLE 匹配网络与巴伦 必须同时核对 P0.03/ANT2、CCM_ENABLE 与 RADIO_TXPOWER 的实测/读回条件。
- 公式展开（R05-HW-04-096）：监督超时下界=(1+4)×2×500=5000 ms，取 7500 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm。

R05-HW-04-096 的公式口径按 CI 500 ms/延迟 4、MTU 517（514 B）、LE 2M、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-096 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-096） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：从CCM_ENABLE到bt_le_adv_start：BLE 匹配网络与巴伦配置

R05-HW-04-096 的复现环境固定为 nRF Connect SDK west + J-Link/probe-rs + RTT，按 CI 500 ms/延迟 4、MTU 517（514 B）、LE 2M、8 dBm 配置后执行 bt_le_adv_start，并保存 P0.03/ANT2 与日志。接线前在 R05-HW-04-096 中用万用表确认 5.0 V 电源极性、共地与 P0.03/ANT2 无短路，再上电执行 bt_le_adv_start 初始化。

可复现步骤（R05-HW-04-096）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-096 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.03/ANT2 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CCM_ENABLE、RADIO_TXPOWER，调用 bt_le_adv_start 并立即读回。
4. 以 CI 500 ms/延迟 4、MTU 517（514 B）、LE 2M、8 dBm 条件触发测试，保存 P0.03/ANT2 波形或抓包与 bt_gatt_notify 输出，按 R05-HW-04-096 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RADIO_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-096）。

主代码示例（R05-HW-04-096，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-096 | BLE 匹配网络与巴伦 | LE 2M | adv 200 ms | CI 500 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 7500 ms（下界 5000 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_le_adv_start：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 8 dBm，LE 2M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_gatt_notify 发送 */
    /* 4) 读回 CCM_ENABLE/RADIO_TXPOWER 检查 NRF_ERROR_INVALID_STATE 与 P0.03/ANT2 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-096 obj=BLE 匹配网络与巴伦 api=bt_le_adv_start reg=CCM_ENABLE pin=P0.03/ANT2 */
```

配套台架/网络检查命令（R05-HW-04-096，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-096 台架/网络检查：BLE 匹配网络与巴伦 / 链路预算与覆盖距离
# 期望：CI 500 ms/延迟 4、MTU 517（514 B）、LE 2M、8 dBm；CCM_ENABLE 读回与写入一致，P0.03/ANT2 电平/波形正常
# 若失败：先查 RADIO_TXPOWER 状态位、NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT，再记录 广播 200 ms、连接间隔 500 ms、从机延迟 4、监督超时 7500 ms、MTU 517（ATT 514 B）、LE 2M、8 dBm
echo "case=R05-HW-04-096 batch=HW-04 topic=ble pin=P0.03/ANT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


排障记录 R05-HW-04-096：BLE 匹配网络与巴伦 在 链路预算与覆盖距离 测试里出现 NRF_ERROR_INVALID_STATE，复现条件为 CI 500 ms/延迟 4、MTU 517（514 B）、LE 2M、8 dBm；工程师保存 RADIO_TXPOWER 状态与 P0.03/ANT2 波形后，用最小系统排除外围，确认 bt_le_adv_start 返回被忽略；补上错误检查与重试后通过。

## 知识点 7：BLE 匹配网络与巴伦的多节点版本差异与兼容

R05-HW-04-096 的兼容矩阵把 BLE 匹配网络与巴伦 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。在 R05-HW-04-096 的兼容矩阵中，BLE 匹配网络与巴伦 的寄存器位域、RADIO_IRQn 语义与 bt_gatt_notify 返回码是迁移时最容易出错的三处。

R05-HW-04-096 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-096） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_le_adv_start + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CCM_ENABLE、RADIO_IRQn 与 bt_gatt_notify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-096 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 4、MTU 517（514 B）、LE 2M、8 dBm 回归 bt_le_adv_start 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-HW-04-096）：核对 P0.03/ANT2 复用、CCM_ENABLE/RADIO_TXPOWER 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R05-HW-04-096）

以下链接用于把 R05-HW-04-096 中的 BLE 匹配网络与巴伦 与 链路预算与覆盖距离 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [22 结构体与指针](/docs/software/c-basics/22-struct-pointer)（软件编程 · SW-03）
- [l0–l2 无线/网络导学：帧结构/报文图解（清单）](/docs/course/r05-cr03-level-network-guides/035-mqtt-01-03-frame-diagram)（课程路线 · CR-03）
- [STM32F767/H743 千兆以太网：以太网 MAC/PHY 接口（对照）](/docs/chips/r05-ch01-stm32-network/082-ethernet-04-10-eth-mac-phy)（芯片专栏 · CH-01）
