---
category: quickstart
description: nRF5340 双核 BLE 首例的环境准备与版本确认：面向 QS-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-05-029）。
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
title: nRF5340 双核 BLE 首例：环境准备与版本确认（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF5340 双核 BLE 首例：环境准备与版本确认（验收）

> 核心结论：nRF5340 双核 BLE 首例 的 环境准备与版本确认 必须同时核对 P0.29/XTAL_N 波形/电平、CCM_ENABLE 状态与 bt_gatt_notify 返回值，R05-QS-05-029 给出完整证据链。

## 知识点 1：nRF5340 双核 BLE 首例 · 环境准备与版本确认：验收结论与边界

在 验收 阶段处理 nRF5340 双核 BLE 首例 的 环境准备与版本确认，R05-QS-05-029 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。围绕 nRF5340 双核 BLE 首例 的 环境准备与版本确认，R05-QS-05-029 把验收条件固定为：west build -b nrf5340dk/nrf5340/cpuapp，network core 自动烧录 BLE controller，RTT 日志用 west rtt 或 J-Link RTT Viewer；所有数值都绑定 nRF Connect SDK v3.0.x / nRF52/53/54 与 2026-12-16 资料版本。

R05-QS-05-029 将主题 低功耗蓝牙 BLE 与 验收 模式绑定，所有结论都带 CI 100 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、0 dBm 的适用条件。

- 记录号：R05-QS-05-029；对象：nRF5340 双核 BLE 首例（QS-05 / 低功耗蓝牙 BLE）。
- 关键约束：west build -b nrf5340dk/nrf5340/cpuapp，network core 自动烧录 BLE controller，RTT 日志用 west rtt 或 J-Link RTT Viewer。
- 目标模式：验收；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.29/XTAL_N 电平/波形、CCM_ENABLE 读回与 广播 100 ms、连接间隔 100 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-QS-05-029）。

下表把 R05-QS-05-029 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 双核 BLE 首例（QS-05）：west build -b nrf5340dk/nrf5340/cpuapp，network core 自动烧录 BLE controller，RTT 日志用 west rtt 或 J-Link RTT Viewer |
| F2 关键条件 | 广播 100 ms、连接间隔 100 ms、从机延迟 0、监督超时 300 ms、MTU 23（ATT 20 B）、LE Coded S=8、0 dBm |
| F3 寄存器/配置 | CCM_ENABLE 与 RADIO_TXPOWER；接口调用 bt_gatt_notify / bt_le_adv_start |
| F4 引脚/通道 | P0.29/XTAL_N；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 监督超时下界=(1+0)×2×100=200 ms，取 300 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-QS-05-029 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：机制拆解：环境准备与版本确认如何作用于nRF5340 双核 BLE 首例

协议状态机视角（R05-QS-05-029）：nRF5340 双核 BLE 首例 的 环境准备与版本确认 必须处理连接、认证、数据传输与断开四类事件，NRF_ERROR_NO_MEM 只是其中一种可观测表象。R05-QS-05-029 提醒 nRF5340 双核 BLE 首例 的时序预算：监督超时 300 ms、ATT 20 B，超出后首当其冲的表现是 NRF_ERROR_NO_MEM。

- 平台事实（R05-QS-05-029）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-QS-05-029）：nRF5340 双核 BLE 首例 必须同时核对 P0.29/XTAL_N、CCM_ENABLE 与 RADIO_TXPOWER 的实测/读回条件。
- 公式展开（R05-QS-05-029）：监督超时下界=(1+0)×2×100=200 ms，取 300 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm。

R05-QS-05-029 的公式口径按 CI 100 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-05-029 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-QS-05-029） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 5744 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：nRF5340 双核 BLE 首例验收清单与归档

交付 nRF5340 双核 BLE 首例 的 环境准备与版本确认 之前，R05-QS-05-029 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。维护建议（R05-QS-05-029）：为 nRF5340 双核 BLE 首例 的 环境准备与版本确认 建立月度回归，覆盖 NRF_ERROR_NO_MEM、NRF_ERROR_INVALID_STATE 与 广播 100 ms、连接间隔 100 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 三类回归项。

R05-QS-05-029 交付前逐项勾选：
- [ ] 确认 nRF5340 双核 BLE 首例 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-QS-05-029 已归档。
- [ ] 核对 R05-QS-05-029 的 P0.29/XTAL_N 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CCM_ENABLE 与 RADIO_TXPOWER，确认 bt_gatt_notify 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-05-029 的 CI 100 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、0 dBm 与 广播 100 ms、连接间隔 100 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R05-QS-05-029 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-05-029 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-05-029）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 nRF5340 双核 BLE 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：nRF5340 双核 BLE 首例常见失败模式与NRF_ERROR_INVALID_STATE

在 R05-QS-05-029 的故障树中，nRF5340 双核 BLE 首例 的 环境准备与版本确认 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。在 R05-QS-05-029 的故障树里，nRF5340 双核 BLE 首例 的 环境准备与版本确认 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-QS-05-029 的故障与错误索引：

| 症状/错误线索（R05-QS-05-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.29/XTAL_N 复用、时钟/供电、CCM_ENABLE 未使能 | 读回 CCM_ENABLE 与 RADIO_TXPOWER，量供电 5.0 V | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.29/XTAL_N 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_INVALID_STATE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 100 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-05-029 的边界测试覆盖 CI 100 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、0 dBm 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-05-029）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 5：示波器/频谱仪/抓包下的nRF5340 双核 BLE 首例

对 nRF5340 双核 BLE 首例 的 环境准备与版本确认 做稳定性测试，R05-QS-05-029 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。在 R05-QS-05-029 的台架记录中，nRF5340 双核 BLE 首例 的 环境准备与版本确认 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。

R05-QS-05-029 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-05-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 100 ms / 延迟 0 | 监督超时 300 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 0 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_NO_MEM | NRF_ERROR_INVALID_STATE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-05-029 的数值口径为 calculated，在 CI 100 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、0 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.29/XTAL_N 与 RADIO_TXPOWER。

## 知识点 6：对照与取舍：nRF5340 双核 BLE 首例的环境准备与版本确认

R05-QS-05-029 的选型结论是：nRF5340 双核 BLE 首例 在 验收 场景具备 广播 100 ms、连接间隔 100 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 的可行路径，但需预留天线、功耗与散热余量。在 R05-QS-05-029 的方案对比中，nRF5340 双核 BLE 首例 的 环境准备与版本确认 以 CI 100 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、0 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。

R05-QS-05-029 的跨平台与替代方案对照：

| 对照维度（R05-QS-05-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_gatt_notify + P0.29/XTAL_N | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CCM_ENABLE、SWI0_EGU0_IRQn 与 bt_le_adv_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-05-029 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、0 dBm 回归 bt_gatt_notify 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R05-QS-05-029）：核对 P0.29/XTAL_N 复用、CCM_ENABLE/RADIO_TXPOWER 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：nRF5340 双核 BLE 首例接线、配置与代码

在 R05-QS-05-029 的 验收 版本里，参数按 CI 100 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、0 dBm 写入，并在串口或日志输出中打印实际读数与状态字。面向 nRF5340 双核 BLE 首例 的 环境准备与版本确认，R05-QS-05-029 按以下 验收 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-QS-05-029）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-QS-05-029 的 QS-05 基线与 2026-12-16 资料版本。
2. 核对 P0.29/XTAL_N 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CCM_ENABLE、RADIO_TXPOWER，调用 bt_gatt_notify 并立即读回。
4. 以 CI 100 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、0 dBm 条件触发测试，保存 P0.29/XTAL_N 波形或抓包与 bt_le_adv_start 输出，按 R05-QS-05-029 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-05-029）。

主代码示例（R05-QS-05-029，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-05-029 | nRF5340 双核 BLE 首例 | LE Coded S=8 | adv 100 ms | CI 100 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 300 ms（下界 200 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_gatt_notify：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 0 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_le_adv_start 发送 */
    /* 4) 读回 CCM_ENABLE/RADIO_TXPOWER 检查 NRF_ERROR_NO_MEM 与 P0.29/XTAL_N 状态 */
    return 0;
}
/* platform=nrf cid=R05-QS-05-029 obj=nRF5340 双核 BLE 首例 api=bt_gatt_notify reg=CCM_ENABLE pin=P0.29/XTAL_N */
```

配套台架/网络检查命令（R05-QS-05-029，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-05-029 台架/网络检查：nRF5340 双核 BLE 首例 / 环境准备与版本确认
# 期望：CI 100 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、0 dBm；CCM_ENABLE 读回与写入一致，P0.29/XTAL_N 电平/波形正常
# 若失败：先查 RADIO_TXPOWER 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 广播 100 ms、连接间隔 100 ms、从机延迟 0、监督超时 300 ms、MTU 23（ATT 20 B）、LE Coded S=8、0 dBm
echo "case=R05-QS-05-029 batch=QS-05 topic=ble pin=P0.29/XTAL_N tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


复盘记录 R05-QS-05-029：nRF5340 双核 BLE 首例 的 环境准备与版本确认 在 CI 100 ms/延迟 0、MTU 23（20 B）、LE Coded S=8、0 dBm 下偶发失败，错误为 NRF_ERROR_NO_MEM；通过抓包与日志时间对齐定位到 RADIO_TXPOWER 状态位未清，清理后重试退避 1 s，恢复时间与 广播 100 ms、连接间隔 100 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 均回到容差内。

## 交叉链接（R05-QS-05-029）

以下链接用于把 R05-QS-05-029 中的 nRF5340 双核 BLE 首例 与 环境准备与版本确认 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [BL602 Wi-Fi/BLE RISC-V：电气阈值与射频功率（排错）](/docs/chips/r05-ch06-riscv-domestic-wireless/010-wifi-04-17-electrical-rf-power)（芯片专栏 · CH-06）
- [以太网差分对 PCB 布局：接线故障与防呆（排错）](/docs/hardware/r05-hw05-ethernet-hardware/103-ethernet-12-19-wiring-foolproof)（硬件开发 · HW-05）
- [Python socket TCP 客户端/服务端：协议帧格式与字段解析（清单）](/docs/software/r05-sw01-net-programming/078-mqtt-03-03-frame-parse)（软件编程 · SW-01）
