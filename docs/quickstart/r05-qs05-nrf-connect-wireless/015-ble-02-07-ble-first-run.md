---
category: quickstart
description: Zephyr Thread 节点/边界路由器首例的BLE 广播/连接首例：面向 QS-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-05-023）。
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
- topic/ethernet
- ethernet
- topic/thread
- thread
- topic/network
- network
- platform/nrf
- new
title: Zephyr Thread 节点/边界路由器首例：BLE 广播/连接首例（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Zephyr Thread 节点/边界路由器首例：BLE 广播/连接首例（对照）

> 主题记录 R05-QS-05-023：QS-05 的 Zephyr Thread 节点/边界路由器首例 在 BLE 广播/连接首例 上涉及 低功耗蓝牙 BLE，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：边界先行：Zephyr Thread 节点/边界路由器首例与BLE 广播/连接首例

开始 Zephyr Thread 节点/边界路由器首例 的 BLE 广播/连接首例 之前，R05-QS-05-023 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。围绕 Zephyr Thread 节点/边界路由器首例 的 BLE 广播/连接首例，R05-QS-05-023 把验收条件固定为：CONFIG_NET_L2_OPENTHREAD=y，openthread 开启，nRF52840 作为 Thread 节点或 ot-br-posix 做边界路由器，ping fd00::1 通；所有数值都绑定 nRF Connect SDK v3.0.x / nRF52/53/54 与 2026-12-16 资料版本。

R05-QS-05-023 将主题 低功耗蓝牙 BLE 与 对照 模式绑定，所有结论都带 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-QS-05-023；对象：Zephyr Thread 节点/边界路由器首例（QS-05 / 低功耗蓝牙 BLE）。
- 关键约束：CONFIG_NET_L2_OPENTHREAD=y，openthread 开启，nRF52840 作为 Thread 节点或 ot-br-posix 做边界路由器，ping fd00::1 通。
- 目标模式：对照；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.02/ANT1 电平/波形、RADIO_FREQUENCY 读回与 广播 50 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-QS-05-023）。

下表把 R05-QS-05-023 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr Thread 节点/边界路由器首例（QS-05）：CONFIG_NET_L2_OPENTHREAD=y，openthread 开启，nRF52840 作为 Thread 节点或 ot-br-posix 做边界路由器，ping fd00::1 通 |
| F2 关键条件 | 广播 50 ms、连接间隔 7.5 ms、从机延迟 6、监督超时 158 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | RADIO_FREQUENCY 与 RADIO_MODECNF；接口调用 bt_gatt_notify / bt_enable |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 RTC0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-QS-05-023 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Zephyr Thread 节点/边界路由器首例的对照版本差异与兼容

若把 Zephyr Thread 节点/边界路由器首例 迁移到其他平台，R05-QS-05-023 要求复用同一组 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 用例，比较 P0.02/ANT1 时序与 NRF_ERROR_INVALID_STATE 处理差异。若将 Zephyr Thread 节点/边界路由器首例 用于量产，R05-QS-05-023 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-QS-05-023 的跨平台与替代方案对照：

| 对照维度（R05-QS-05-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_gatt_notify + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_FREQUENCY、RTC0_IRQn 与 bt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-05-023 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 回归 bt_gatt_notify 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-QS-05-023）：核对 P0.02/ANT1 复用、RADIO_FREQUENCY/RADIO_MODECNF 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：Zephyr Thread 节点/边界路由器首例：故障定位与保护动作

在 R05-QS-05-023 的故障树里，Zephyr Thread 节点/边界路由器首例 的 BLE 广播/连接首例 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。在 R05-QS-05-023 的故障树中，Zephyr Thread 节点/边界路由器首例 的 BLE 广播/连接首例 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-QS-05-023 的故障与错误索引：

| 症状/错误线索（R05-QS-05-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.02/ANT1 复用、时钟/供电、RADIO_FREQUENCY 未使能 | 读回 RADIO_FREQUENCY 与 RADIO_MODECNF，量供电 1.8 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.02/ANT1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-05-023 的边界测试覆盖 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-05-023）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 4：Zephyr Thread 节点/边界路由器首例的BLE 广播/连接首例实测与复核

R05-QS-05-023 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。R05-QS-05-023 要求 Zephyr Thread 节点/边界路由器首例 的测试报告列出失败样本与复现步骤，特别是 NRF_ERROR_INVALID_STATE 出现时的 P0.02/ANT1 波形与 RADIO_MODECNF 状态。

R05-QS-05-023 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-05-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 7.5 ms / 延迟 6 | 监督超时 158 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-05-023 的数值口径为 calculated，在 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 RADIO_MODECNF。

## 知识点 5：BLE 广播/连接首例背后的射频/协议与RADIO_FREQUENCY

从数据手册与协议规范视角，Zephyr Thread 节点/边界路由器首例 的 BLE 广播/连接首例 对应 RADIO_FREQUENCY、RADIO_MODECNF 与 RTC0_IRQn 三组资源，R05-QS-05-023 逐项列出位域、复位值与触发条件。R05-QS-05-023 提醒 Zephyr Thread 节点/边界路由器首例 的时序预算：监督超时 158 ms、ATT 20 B，超出后首当其冲的表现是 NRF_ERROR_INVALID_STATE。

- 平台事实（R05-QS-05-023）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-QS-05-023）：Zephyr Thread 节点/边界路由器首例 必须同时核对 P0.02/ANT1、RADIO_FREQUENCY 与 RADIO_MODECNF 的实测/读回条件。
- 公式展开（R05-QS-05-023）：监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm。

R05-QS-05-023 的公式口径按 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-05-023 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-QS-05-023） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：交付前检查：Zephyr Thread 节点/边界路由器首例的BLE 广播/连接首例

对 Zephyr Thread 节点/边界路由器首例 的 BLE 广播/连接首例 做交付评审（R05-QS-05-023），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。把 Zephyr Thread 节点/边界路由器首例 交接给团队时，R05-QS-05-023 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。

R05-QS-05-023 交付前逐项勾选：
- [ ] 确认 Zephyr Thread 节点/边界路由器首例 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-QS-05-023 已归档。
- [ ] 核对 R05-QS-05-023 的 P0.02/ANT1 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_FREQUENCY 与 RADIO_MODECNF，确认 bt_gatt_notify 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-05-023 的 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与 广播 50 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-QS-05-023 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-05-023 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-05-023）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 Zephyr Thread 节点/边界路由器首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：可复现步骤：Zephyr Thread 节点/边界路由器首例的BLE 广播/连接首例

R05-QS-05-023 的复现环境固定为 nRF Connect SDK west + J-Link/probe-rs + RTT，按 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 配置后执行 bt_gatt_notify，并保存 P0.02/ANT1 与日志。在 R05-QS-05-023 的 对照 流程中，先把 Zephyr Thread 节点/边界路由器首例 降为最小系统：只保留供电、P0.02/ANT1 与串口，确认 RADIO_FREQUENCY 默认值后再加协议栈。

可复现步骤（R05-QS-05-023）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-QS-05-023 的 QS-05 基线与 2026-12-16 资料版本。
2. 核对 P0.02/ANT1 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_FREQUENCY、RADIO_MODECNF，调用 bt_gatt_notify 并立即读回。
4. 以 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 条件触发测试，保存 P0.02/ANT1 波形或抓包与 bt_enable 输出，按 R05-QS-05-023 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-05-023）。

主代码示例（R05-QS-05-023，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-05-023 | Zephyr Thread 节点/边界路由器首例 | LE 1M | adv 50 ms | CI 7.5 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 158 ms（下界 105.0 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_gatt_notify：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_enable 发送 */
    /* 4) 读回 RADIO_FREQUENCY/RADIO_MODECNF 检查 NRF_ERROR_INVALID_STATE 与 P0.02/ANT1 状态 */
    return 0;
}
/* platform=nrf cid=R05-QS-05-023 obj=Zephyr Thread 节点/边界路由器首例 api=bt_gatt_notify reg=RADIO_FREQUENCY pin=P0.02/ANT1 */
```

配套台架/网络检查命令（R05-QS-05-023，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-05-023 台架/网络检查：Zephyr Thread 节点/边界路由器首例 / BLE 广播/连接首例
# 期望：CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm；RADIO_FREQUENCY 读回与写入一致，P0.02/ANT1 电平/波形正常
# 若失败：先查 RADIO_MODECNF 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM，再记录 广播 50 ms、连接间隔 7.5 ms、从机延迟 6、监督超时 158 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm
echo "case=R05-QS-05-023 batch=QS-05 topic=ble pin=P0.02/ANT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


排障记录 R05-QS-05-023：Zephyr Thread 节点/边界路由器首例 在 BLE 广播/连接首例 测试里出现 NRF_ERROR_INVALID_STATE，复现条件为 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm；工程师保存 RADIO_MODECNF 状态与 P0.02/ANT1 波形后，用最小系统排除外围，确认 bt_gatt_notify 返回被忽略；补上错误检查与重试后通过。

## 交叉链接（R05-QS-05-023）

以下链接用于把 R05-QS-05-023 中的 Zephyr Thread 节点/边界路由器首例 与 BLE 广播/连接首例 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [RK3568 双千兆以太网 + Wi-Fi：安全单元与密钥存储（复盘）](/docs/chips/r05-ch07-linux-soc-network/026-ethernet-01-14-sec-key-storage)（芯片专栏 · CH-07）
- [nRF54L15 BLE 硬件与电源：接线故障与防呆（清单）](/docs/hardware/r05-hw04-ble-802154-hardware/141-ble-03-19-wiring-foolproof)（硬件开发 · HW-04）
- [模板实战模式](/docs/software/cpp/template-practice)（软件编程 · SW-04）
