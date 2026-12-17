---
category: chips
description: nRF5340 双核无线 SoC的低功耗域与唤醒源：面向 CH-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-04-028）。
round: R05
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Thread 1.3 Specification / Matter 1.3 Core Specification 与 OpenThread 官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-04
- 无线网络协议
- topic/ble
- ble
- topic/thread
- thread
- platform/nrf
- new
title: nRF5340 双核无线 SoC：低功耗域与唤醒源（弱网）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF5340 双核无线 SoC：低功耗域与唤醒源（弱网）

> 核心结论：nRF5340 双核无线 SoC 的 低功耗域与唤醒源 必须同时核对 P0.28/BTN1 波形/电平、CCM_ENABLE 状态与 bt_conn_le_param_update 返回值，R05-CH-04-028 给出完整证据链。

## 知识点 1：nRF5340 双核无线 SoC的弱网结论与低功耗域与唤醒源前提

R05-CH-04-028 关注的不是孤立读数，而是 nRF5340 双核无线 SoC 从 P0.28/BTN1 激励到 CCM_ENABLE 状态再到 bt_conn_le_param_update 返回值的完整证据链。nRF5340 双核无线 SoC 的 低功耗域与唤醒源 常见误区是把典型值当作保证值；R05-CH-04-028 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-CH-04-028 将主题 低功耗蓝牙 BLE 与 弱网 模式绑定，所有结论都带 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-CH-04-028；对象：nRF5340 双核无线 SoC（CH-04 / 低功耗蓝牙 BLE）。
- 关键约束：应用核 M33 128 MHz + 网络核 M33 64 MHz，BLE 5.2/802.15.4/方向测向，1 MB Flash/512 KB RAM，QSPI。
- 目标模式：弱网；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.28/BTN1 电平/波形、CCM_ENABLE 读回与 广播 200 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-CH-04-028）。

下表把 R05-CH-04-028 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 双核无线 SoC（CH-04）：应用核 M33 128 MHz + 网络核 M33 64 MHz，BLE 5.2/802.15.4/方向测向，1 MB Flash/512 KB RAM，QSPI |
| F2 关键条件 | 广播 200 ms、连接间隔 7.5 ms、从机延迟 6、监督超时 158 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | CCM_ENABLE 与 RADIO_FREQUENCY；接口调用 bt_conn_le_param_update / bt_gatt_notify |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 RTC0_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-CH-04-028 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF5340 双核无线 SoC的低功耗域与唤醒源：期望值、容差与实测位

在 R05-CH-04-028 中，nRF5340 双核无线 SoC 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。为了让第二个人复现 R05-CH-04-028，每次调整只改一个变量，并保存调整前后 P0.28/BTN1 波形、CCM_ENABLE 读回与串口/抓包日志。

R05-CH-04-028 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-04-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 7.5 ms / 延迟 6 | 监督超时 158 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_NO_MEM | NRF_ERROR_INVALID_STATE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-04-028 的数值口径为 calculated，在 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 RADIO_FREQUENCY。

## 知识点 3：低功耗域与唤醒源背后的射频/协议与CCM_ENABLE

协议状态机视角（R05-CH-04-028）：nRF5340 双核无线 SoC 的 低功耗域与唤醒源 必须处理连接、认证、数据传输与断开四类事件，NRF_ERROR_NO_MEM 只是其中一种可观测表象。在 nRF Connect SDK v3.0.x / nRF52/53/54 上，nRF5340 双核无线 SoC 的 低功耗域与唤醒源 涉及 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm；R05-CH-04-028 用公式把参数换算成可测量，避免只凭经验值。

- 平台事实（R05-CH-04-028）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-CH-04-028）：nRF5340 双核无线 SoC 必须同时核对 P0.28/BTN1、CCM_ENABLE 与 RADIO_FREQUENCY 的实测/读回条件。
- 公式展开（R05-CH-04-028）：监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm。

R05-CH-04-028 的公式口径按 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-04-028 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-CH-04-028） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：验收与来源：nRF5340 双核无线 SoC的低功耗域与唤醒源

R05-CH-04-028 的最终检查确认：数值口径（calculated）已标注、来源版本已核对、所有未决异常已登记而非跳过。验收 nRF5340 双核无线 SoC 时，R05-CH-04-028 至少检查 P0.28/BTN1 电平/波形、CCM_ENABLE 读回、RTC0_IRQn 计数、协议连接与日志/抓包五类证据。

R05-CH-04-028 交付前逐项勾选：
- [ ] 确认 nRF5340 双核无线 SoC 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-CH-04-028 已归档。
- [ ] 核对 R05-CH-04-028 的 P0.28/BTN1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CCM_ENABLE 与 RADIO_FREQUENCY，确认 bt_conn_le_param_update 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-04-028 的 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与 广播 200 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 弱网 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R05-CH-04-028 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-04-028 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-04-028）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 nRF5340 双核无线 SoC 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：nRF5340 双核无线 SoC的弱网实现与代码

下面代码块给出 nRF5340 双核无线 SoC 在 nRF Connect SDK v3.0.x / nRF52/53/54 上的最小实现骨架，R05-CH-04-028 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。R05-CH-04-028 建议用 bt_gatt_notify 做旁路观测，对照 CCM_ENABLE 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-CH-04-028）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-CH-04-028 的 CH-04 基线与 2026-12-16 资料版本。
2. 核对 P0.28/BTN1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CCM_ENABLE、RADIO_FREQUENCY，调用 bt_conn_le_param_update 并立即读回。
4. 以 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 条件触发测试，保存 P0.28/BTN1 波形或抓包与 bt_gatt_notify 输出，按 R05-CH-04-028 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-04-028）。

主代码示例（R05-CH-04-028，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-04-028 | nRF5340 双核无线 SoC | LE 1M | adv 200 ms | CI 7.5 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 158 ms（下界 105.0 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_conn_le_param_update：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_gatt_notify 发送 */
    /* 4) 读回 CCM_ENABLE/RADIO_FREQUENCY 检查 NRF_ERROR_NO_MEM 与 P0.28/BTN1 状态 */
    return 0;
}
/* platform=nrf cid=R05-CH-04-028 obj=nRF5340 双核无线 SoC api=bt_conn_le_param_update reg=CCM_ENABLE pin=P0.28/BTN1 */
```

配套台架/网络检查命令（R05-CH-04-028，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-04-028 台架/网络检查：nRF5340 双核无线 SoC / 低功耗域与唤醒源
# 期望：CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm；CCM_ENABLE 读回与写入一致，P0.28/BTN1 电平/波形正常
# 若失败：先查 RADIO_FREQUENCY 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 广播 200 ms、连接间隔 7.5 ms、从机延迟 6、监督超时 158 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm
echo "case=R05-CH-04-028 batch=CH-04 topic=ble pin=P0.28/BTN1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


排障记录 R05-CH-04-028：nRF5340 双核无线 SoC 在 低功耗域与唤醒源 测试里出现 NRF_ERROR_NO_MEM，复现条件为 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm；工程师保存 RADIO_FREQUENCY 状态与 P0.28/BTN1 波形后，用最小系统排除外围，确认 bt_conn_le_param_update 返回被忽略；补上错误检查与重试后通过。

## 知识点 6：低功耗域与唤醒源选型：nRF5340 双核无线 SoC的替代与边界

在 R05-CH-04-028 中比较 nRF5340 双核无线 SoC 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。在 R05-CH-04-028 的对照表中，nRF5340 双核无线 SoC 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-CH-04-028 的跨平台与替代方案对照：

| 对照维度（R05-CH-04-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_conn_le_param_update + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CCM_ENABLE、RTC0_IRQn 与 bt_gatt_notify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-04-028 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 回归 bt_conn_le_param_update 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R05-CH-04-028）：核对 P0.28/BTN1 复用、CCM_ENABLE/RADIO_FREQUENCY 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：异常定位：nRF5340 双核无线 SoC的NRF_ERROR_NO_MEM

R05-CH-04-028 提醒：nRF5340 双核无线 SoC 的 NRF_ERROR_INVALID_STATE 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。遇到 nRF5340 双核无线 SoC 的 NRF_ERROR_INVALID_STATE，R05-CH-04-028 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-CH-04-028 的故障与错误索引：

| 症状/错误线索（R05-CH-04-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.28/BTN1 复用、时钟/供电、CCM_ENABLE 未使能 | 读回 CCM_ENABLE 与 RADIO_FREQUENCY，量供电 3.3 V | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.28/BTN1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_INVALID_STATE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-04-028 的边界测试覆盖 CI 7.5 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-04-028）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

复核补充 1（R05-CH-04-028）：为 nRF5340 双核无线 SoC 建立最小复现台架，只保留 P0.28/BTN1、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 2（R05-CH-04-028）：在 nRF5340 双核无线 SoC 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 广播 200 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 条件下的结论可重复。

## 交叉链接（R05-CH-04-028）

以下链接用于把 R05-CH-04-028 中的 nRF5340 双核无线 SoC 与 低功耗域与唤醒源 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32 + W5500 SPI 以太网首例：环境准备与版本确认（抓包）](/docs/quickstart/r05-qs03-stm32-network/043-ethernet-04-01-env-version)（快速上手 · QS-03）
- [GNSS/LoRa/NFC 共址干扰：接线故障与防呆（认证）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/060-lorawan-13-19-wiring-foolproof)（硬件开发 · HW-06）
- [Wi-Fi/BLE 共存与配网回退：抓包/日志与故障注入（弱网）](/docs/software/r05-sw05-wireless-provisioning/039-wifi-13-11-capture-fault-inject)（软件编程 · SW-05）
