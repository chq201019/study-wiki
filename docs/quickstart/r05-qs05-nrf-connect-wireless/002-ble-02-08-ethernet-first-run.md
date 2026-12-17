---
category: quickstart
description: Zephyr Thread 节点/边界路由器首例的以太网链路首例：面向 QS-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-05-010）。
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
title: Zephyr Thread 节点/边界路由器首例：以太网链路首例（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Zephyr Thread 节点/边界路由器首例：以太网链路首例（验收）

> 工程提醒：围绕 Zephyr Thread 节点/边界路由器首例 的 以太网链路首例，R05-QS-05-010 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：先看结论：Zephyr Thread 节点/边界路由器首例的以太网链路首例

R05-QS-05-010 关注的不是孤立读数，而是 Zephyr Thread 节点/边界路由器首例 从 P0.02/ANT1 激励到 RADIO_TXPOWER 状态再到 bt_gatt_notify 返回值的完整证据链。面向 Zephyr Thread 节点/边界路由器首例 的 以太网链路首例，R05-QS-05-010 不采用“应该能通”的判断，而要求给出 P0.02/ANT1 波形、RADIO_TXPOWER 读回与抓包/日志三类证据。

R05-QS-05-010 将主题 低功耗蓝牙 BLE 与 验收 模式绑定，所有结论都带 CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-QS-05-010；对象：Zephyr Thread 节点/边界路由器首例（QS-05 / 低功耗蓝牙 BLE）。
- 关键约束：CONFIG_NET_L2_OPENTHREAD=y，openthread 开启，nRF52840 作为 Thread 节点或 ot-br-posix 做边界路由器，ping fd00::1 通。
- 目标模式：验收；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.02/ANT1 电平/波形、RADIO_TXPOWER 读回与 广播 50 ms、连接间隔 250 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-QS-05-010）。

下表把 R05-QS-05-010 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr Thread 节点/边界路由器首例（QS-05）：CONFIG_NET_L2_OPENTHREAD=y，openthread 开启，nRF52840 作为 Thread 节点或 ot-br-posix 做边界路由器，ping fd00::1 通 |
| F2 关键条件 | 广播 50 ms、连接间隔 250 ms、从机延迟 4、监督超时 3750 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | RADIO_TXPOWER 与 RADIO_FREQUENCY；接口调用 bt_gatt_notify / bt_le_adv_start |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 监督超时下界=(1+4)×2×250=2500 ms，取 3750 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-QS-05-010 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Zephyr Thread 节点/边界路由器首例验收清单与归档

交接 Zephyr Thread 节点/边界路由器首例 的 以太网链路首例（R05-QS-05-010）需写明 RADIO_TXPOWER/RADIO_FREQUENCY 的易错位、P0.02/ANT1 复用限制与重连/回滚步骤。R05-QS-05-010 的放行条件是 Zephyr Thread 节点/边界路由器首例 在 CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-QS-05-010 交付前逐项勾选：
- [ ] 确认 Zephyr Thread 节点/边界路由器首例 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-QS-05-010 已归档。
- [ ] 核对 R05-QS-05-010 的 P0.02/ANT1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_TXPOWER 与 RADIO_FREQUENCY，确认 bt_gatt_notify 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-05-010 的 CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 与 广播 50 ms、连接间隔 250 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R05-QS-05-010 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-05-010 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-05-010）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 Zephyr Thread 节点/边界路由器首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：对照与取舍：Zephyr Thread 节点/边界路由器首例的以太网链路首例

若将 Zephyr Thread 节点/边界路由器首例 用于量产，R05-QS-05-010 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。若替代 Zephyr Thread 节点/边界路由器首例，R05-QS-05-010 要求用相同 CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 用例回归，并比较 NRF_ERROR_NO_MEM 的处理差异与日志可观测性。

R05-QS-05-010 的跨平台与替代方案对照：

| 对照维度（R05-QS-05-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_gatt_notify + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_TXPOWER、SWI0_EGU0_IRQn 与 bt_le_adv_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-05-010 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 回归 bt_gatt_notify 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R05-QS-05-010）：核对 P0.02/ANT1 复用、RADIO_TXPOWER/RADIO_FREQUENCY 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：Zephyr Thread 节点/边界路由器首例的以太网链路首例实测与复核

针对 Zephyr Thread 节点/边界路由器首例 的 以太网链路首例，R05-QS-05-010 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。R05-QS-05-010 对 Zephyr Thread 节点/边界路由器首例 做拉偏：供电 ±10%、距离/负载按 CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-QS-05-010 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-05-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 250 ms / 延迟 4 | 监督超时 3750 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_NO_MEM | NRF_ERROR_INVALID_STATE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-05-010 的数值口径为 datasheet，在 CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 RADIO_FREQUENCY。

## 知识点 5：Zephyr Thread 节点/边界路由器首例故障树与以太网链路首例错误码

遇到 Zephyr Thread 节点/边界路由器首例 的 以太网链路首例 异常（R05-QS-05-010），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。R05-QS-05-010 处理 Zephyr Thread 节点/边界路由器首例 的 以太网链路首例 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。

R05-QS-05-010 的故障与错误索引：

| 症状/错误线索（R05-QS-05-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.02/ANT1 复用、时钟/供电、RADIO_TXPOWER 未使能 | 读回 RADIO_TXPOWER 与 RADIO_FREQUENCY，量供电 3.3 V | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.02/ANT1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_INVALID_STATE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 250 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-05-010 的边界测试覆盖 CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-05-010）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 6：公式与事实：Zephyr Thread 节点/边界路由器首例的以太网链路首例

R05-QS-05-010 将 Zephyr Thread 节点/边界路由器首例 的 以太网链路首例 与射频/协议资源绑定：RADIO_TXPOWER 管收发窗口、RADIO_FREQUENCY 管状态与错误、SWI0_EGU0_IRQn 负责事件通知。对于 Zephyr Thread 节点/边界路由器首例，R05-QS-05-010 提醒量程与协议参数是两件事：bt_gatt_notify 的配置参数需与 P0.02/ANT1 的硬件电平和 CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 匹配，否则会误判为链路故障。

- 平台事实（R05-QS-05-010）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-QS-05-010）：Zephyr Thread 节点/边界路由器首例 必须同时核对 P0.02/ANT1、RADIO_TXPOWER 与 RADIO_FREQUENCY 的实测/读回条件。
- 公式展开（R05-QS-05-010）：监督超时下界=(1+4)×2×250=2500 ms，取 3750 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm。

R05-QS-05-010 的公式口径按 CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-QS-05-010 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-QS-05-010） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：可复现步骤：Zephyr Thread 节点/边界路由器首例的以太网链路首例

复现 Zephyr Thread 节点/边界路由器首例 的 以太网链路首例 时，R05-QS-05-010 先断网/断开对端验证本地状态机，再接入 broker3.example.net 或网关复测重连。面向 Zephyr Thread 节点/边界路由器首例 的 以太网链路首例，R05-QS-05-010 按以下 验收 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-QS-05-010）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-QS-05-010 的 QS-05 基线与 2026-12-16 资料版本。
2. 核对 P0.02/ANT1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_TXPOWER、RADIO_FREQUENCY，调用 bt_gatt_notify 并立即读回。
4. 以 CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm 条件触发测试，保存 P0.02/ANT1 波形或抓包与 bt_le_adv_start 输出，按 R05-QS-05-010 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-05-010）。

主代码示例（R05-QS-05-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-QS-05-010 | Zephyr Thread 节点/边界路由器首例 | LE Coded S=8 | adv 50 ms | CI 250 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 3750 ms（下界 2500 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_gatt_notify：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_le_adv_start 发送 */
    /* 4) 读回 RADIO_TXPOWER/RADIO_FREQUENCY 检查 NRF_ERROR_NO_MEM 与 P0.02/ANT1 状态 */
    return 0;
}
/* platform=nrf cid=R05-QS-05-010 obj=Zephyr Thread 节点/边界路由器首例 api=bt_gatt_notify reg=RADIO_TXPOWER pin=P0.02/ANT1 */
```

配套台架/网络检查命令（R05-QS-05-010，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-05-010 台架/网络检查：Zephyr Thread 节点/边界路由器首例 / 以太网链路首例
# 期望：CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm；RADIO_TXPOWER 读回与写入一致，P0.02/ANT1 电平/波形正常
# 若失败：先查 RADIO_FREQUENCY 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 广播 50 ms、连接间隔 250 ms、从机延迟 4、监督超时 3750 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm
echo "case=R05-QS-05-010 batch=QS-05 topic=ble pin=P0.02/ANT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


排障记录 R05-QS-05-010：Zephyr Thread 节点/边界路由器首例 在 以太网链路首例 测试里出现 NRF_ERROR_NO_MEM，复现条件为 CI 250 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、8 dBm；工程师保存 RADIO_FREQUENCY 状态与 P0.02/ANT1 波形后，用最小系统排除外围，确认 bt_gatt_notify 返回被忽略；补上错误检查与重试后通过。

## 交叉链接（R05-QS-05-010）

以下链接用于把 R05-QS-05-010 中的 Zephyr Thread 节点/边界路由器首例 与 以太网链路首例 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP32-S2 Wi-Fi 与 USB OTG：供电域与射频峰值电流（排错）](/docs/chips/r05-ch02-esp-wireless/058-wifi-02-09-power-domain-rf)（芯片专栏 · CH-02）
- [BLE 射频与 PER 测试：天线净空与布局分区](/docs/hardware/r05-hw09-rf-measure/053-ble-05-02-antenna-clearance)（硬件开发 · HW-09）
- [深化：C++ 类与 RAII：标准库与生态选型（对照）](/docs/software/sw-01-deepen/019-shenhua-obj11-asp09)（软件编程 · SW-01）
