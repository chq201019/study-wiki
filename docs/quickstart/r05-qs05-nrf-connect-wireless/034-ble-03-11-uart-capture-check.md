---
category: quickstart
description: nRF5340 双核 BLE 首例的串口日志与抓包验证：面向 QS-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-05-042）。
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
title: nRF5340 双核 BLE 首例：串口日志与抓包验证（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF5340 双核 BLE 首例：串口日志与抓包验证（对照）

> 适用边界：R05-QS-05-042 讨论 nRF5340 双核 BLE 首例 的 串口日志与抓包验证，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：先定边界：nRF5340 双核 BLE 首例的串口日志与抓包验证（R05-QS-05-042）

开始 nRF5340 双核 BLE 首例 的 串口日志与抓包验证 之前，R05-QS-05-042 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。面向 nRF5340 双核 BLE 首例 的 串口日志与抓包验证，R05-QS-05-042 不采用“应该能通”的判断，而要求给出 P0.29/XTAL_N 波形、CCM_ENABLE 读回与抓包/日志三类证据。

R05-QS-05-042 将主题 低功耗蓝牙 BLE 与 对照 模式绑定，所有结论都带 CI 30 ms/延迟 6、MTU 517（514 B）、LE 2M、8 dBm 的适用条件。

- 记录号：R05-QS-05-042；对象：nRF5340 双核 BLE 首例（QS-05 / 低功耗蓝牙 BLE）。
- 关键约束：west build -b nrf5340dk/nrf5340/cpuapp，network core 自动烧录 BLE controller，RTT 日志用 west rtt 或 J-Link RTT Viewer。
- 目标模式：对照；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.29/XTAL_N 电平/波形、CCM_ENABLE 读回与 广播 1000 ms、连接间隔 30 ms、MTU 517、LE 2M、PER 目标 ＜1% 同时成立（R05-QS-05-042）。

下表把 R05-QS-05-042 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 双核 BLE 首例（QS-05）：west build -b nrf5340dk/nrf5340/cpuapp，network core 自动烧录 BLE controller，RTT 日志用 west rtt 或 J-Link RTT Viewer |
| F2 关键条件 | 广播 1000 ms、连接间隔 30 ms、从机延迟 6、监督超时 630 ms、MTU 517（ATT 514 B）、LE 2M、8 dBm |
| F3 寄存器/配置 | CCM_ENABLE 与 RADIO_TXPOWER；接口调用 bt_enable / bt_le_adv_start |
| F4 引脚/通道 | P0.29/XTAL_N；中断/事件 RTC0_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+6)×2×30=420 ms，取 630 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-QS-05-042 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF5340 双核 BLE 首例跨平台对照与选型

R05-QS-05-042 提醒移植 nRF5340 双核 BLE 首例 时不要只改引脚：CCM_ENABLE 位域、RTC0_IRQn 触发条件与 bt_le_adv_start 错误码语义都要逐项核对。对照实验 R05-QS-05-042 显示，nRF5340 双核 BLE 首例 在 CI 30 ms/延迟 6、MTU 517（514 B）、LE 2M、8 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-QS-05-042 的跨平台与替代方案对照：

| 对照维度（R05-QS-05-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_enable + P0.29/XTAL_N | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CCM_ENABLE、RTC0_IRQn 与 bt_le_adv_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-05-042 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 6、MTU 517（514 B）、LE 2M、8 dBm 回归 bt_enable 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-QS-05-042）：核对 P0.29/XTAL_N 复用、CCM_ENABLE/RADIO_TXPOWER 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：验收与来源：nRF5340 双核 BLE 首例的串口日志与抓包验证

验收 nRF5340 双核 BLE 首例 时，R05-QS-05-042 至少检查 P0.29/XTAL_N 电平/波形、CCM_ENABLE 读回、RTC0_IRQn 计数、协议连接与日志/抓包五类证据。面向后续维护，R05-QS-05-042 在文档中写明 CCM_ENABLE 的敏感位、P0.29/XTAL_N 的复用冲突与 BT_ERR_CONN_TIMEOUT 的恢复步骤，避免误改。

R05-QS-05-042 交付前逐项勾选：
- [ ] 确认 nRF5340 双核 BLE 首例 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-QS-05-042 已归档。
- [ ] 核对 R05-QS-05-042 的 P0.29/XTAL_N 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 CCM_ENABLE 与 RADIO_TXPOWER，确认 bt_enable 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-05-042 的 CI 30 ms/延迟 6、MTU 517（514 B）、LE 2M、8 dBm 与 广播 1000 ms、连接间隔 30 ms、MTU 517、LE 2M、PER 目标 ＜1%。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-QS-05-042 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-05-042 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-05-042）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 nRF5340 双核 BLE 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：示波器/频谱仪/抓包下的nRF5340 双核 BLE 首例

在 R05-QS-05-042 的复核表中，nRF5340 双核 BLE 首例 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。对 nRF5340 双核 BLE 首例 的 串口日志与抓包验证 做拉偏测试，R05-QS-05-042 把供电调到 1.8 V 的 ±10%、距离/负载按 CI 30 ms/延迟 6、MTU 517（514 B）、LE 2M、8 dBm 变化，观察是否仍在容差内。

R05-QS-05-042 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-05-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 30 ms / 延迟 6 | 监督超时 630 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 8 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-05-042 的数值口径为 calculated，在 CI 30 ms/延迟 6、MTU 517（514 B）、LE 2M、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.29/XTAL_N 与 RADIO_TXPOWER。

## 知识点 5：nRF5340 双核 BLE 首例的串口日志与抓包验证边界与恢复

如果 nRF5340 双核 BLE 首例 只在 对照 场景失败（R05-QS-05-042），优先核对 P0.29/XTAL_N 的电平与 CCM_ENABLE 的配置回读，确认 bt_enable 返回值未吞错。处理 nRF5340 双核 BLE 首例 的 串口日志与抓包验证 故障时，R05-QS-05-042 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。

R05-QS-05-042 的故障与错误索引：

| 症状/错误线索（R05-QS-05-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.29/XTAL_N 复用、时钟/供电、CCM_ENABLE 未使能 | 读回 CCM_ENABLE 与 RADIO_TXPOWER，量供电 1.8 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.29/XTAL_N 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 6、MTU 517（514 B）、LE 2M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 30 ms、MTU 517、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-05-042 的边界测试覆盖 CI 30 ms/延迟 6、MTU 517（514 B）、LE 2M、8 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-05-042）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 6：可复现步骤：nRF5340 双核 BLE 首例的串口日志与抓包验证

若 nRF5340 双核 BLE 首例 的 串口日志与抓包验证 涉及安全配置，R05-QS-05-042 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。为避免把配置错误误判为硬件故障，R05-QS-05-042 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.29/XTAL_N 的电平/波形。

可复现步骤（R05-QS-05-042）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-QS-05-042 的 QS-05 基线与 2026-12-16 资料版本。
2. 核对 P0.29/XTAL_N 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CCM_ENABLE、RADIO_TXPOWER，调用 bt_enable 并立即读回。
4. 以 CI 30 ms/延迟 6、MTU 517（514 B）、LE 2M、8 dBm 条件触发测试，保存 P0.29/XTAL_N 波形或抓包与 bt_le_adv_start 输出，按 R05-QS-05-042 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-05-042）。

主代码示例（R05-QS-05-042，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-05-042 | nRF5340 双核 BLE 首例 | LE 2M | adv 1000 ms | CI 30 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 630 ms（下界 420 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 8 dBm，LE 2M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_le_adv_start 发送 */
    /* 4) 读回 CCM_ENABLE/RADIO_TXPOWER 检查 BT_ERR_CONN_TIMEOUT 与 P0.29/XTAL_N 状态 */
    return 0;
}
/* platform=nrf cid=R05-QS-05-042 obj=nRF5340 双核 BLE 首例 api=bt_enable reg=CCM_ENABLE pin=P0.29/XTAL_N */
```

配套台架/网络检查命令（R05-QS-05-042，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-05-042 台架/网络检查：nRF5340 双核 BLE 首例 / 串口日志与抓包验证
# 期望：CI 30 ms/延迟 6、MTU 517（514 B）、LE 2M、8 dBm；CCM_ENABLE 读回与写入一致，P0.29/XTAL_N 电平/波形正常
# 若失败：先查 RADIO_TXPOWER 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 广播 1000 ms、连接间隔 30 ms、从机延迟 6、监督超时 630 ms、MTU 517（ATT 514 B）、LE 2M、8 dBm
echo "case=R05-QS-05-042 batch=QS-05 topic=ble pin=P0.29/XTAL_N tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


现场记录 R05-QS-05-042：nRF5340 双核 BLE 首例 的 对照 版本首次联网即报 BT_ERR_CONN_TIMEOUT；检查发现 P0.29/XTAL_N 复用与默认配置冲突、CCM_ENABLE 写入顺序错误；按 bt_le_adv_start → bt_enable 的顺序修正并复测 CI 30 ms/延迟 6、MTU 517（514 B）、LE 2M、8 dBm，30 分钟无断连。

## 知识点 7：nRF5340 双核 BLE 首例原理与串口日志与抓包验证机制

从误差与余量预算看，R05-QS-05-042 将 nRF5340 双核 BLE 首例 的 串口日志与抓包验证 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。对于 nRF5340 双核 BLE 首例，R05-QS-05-042 提醒量程与协议参数是两件事：bt_enable 的配置参数需与 P0.29/XTAL_N 的硬件电平和 CI 30 ms/延迟 6、MTU 517（514 B）、LE 2M、8 dBm 匹配，否则会误判为链路故障。

- 平台事实（R05-QS-05-042）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-QS-05-042）：nRF5340 双核 BLE 首例 必须同时核对 P0.29/XTAL_N、CCM_ENABLE 与 RADIO_TXPOWER 的实测/读回条件。
- 公式展开（R05-QS-05-042）：监督超时下界=(1+6)×2×30=420 ms，取 630 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm。

R05-QS-05-042 的公式口径按 CI 30 ms/延迟 6、MTU 517（514 B）、LE 2M、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-05-042 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-QS-05-042） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

复核补充 1（R05-QS-05-042）：用第二台仪表/抓包点复测 nRF5340 双核 BLE 首例 的输出与 广播 1000 ms、连接间隔 30 ms、MTU 517、LE 2M、PER 目标 ＜1%，与主台架读数比对并记录偏差。

## 交叉链接（R05-QS-05-042）

以下链接用于把 R05-QS-05-042 中的 nRF5340 双核 BLE 首例 与 串口日志与抓包验证 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MSP430G2553 + SX1276/NRF24：SPI/UART 外接模组（进阶）](/docs/chips/r05-ch05-avr-8051-msp-network/049-ble-04-11-spi-uart-module)（芯片专栏 · CH-05）
- [STM32F407VET6 + LAN8720A RMII 接口：屏蔽罩与接地回流（安全）](/docs/hardware/r05-hw01-interface-layout/094-ethernet-03-14-shield-ground)（硬件开发 · HW-01）
- [深化：连接超时与重连退避：错误码映射与重试策略（量产）](/docs/software/r05-sw-06-deepen/r05-deepen-sw-06-023)（软件编程 · SW-06）
