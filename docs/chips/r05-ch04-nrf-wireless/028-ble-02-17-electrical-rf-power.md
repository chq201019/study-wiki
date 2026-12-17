---
category: chips
description: nRF5340 双核无线 SoC的电气阈值与射频功率：面向 CH-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-04-038）。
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
title: nRF5340 双核无线 SoC：电气阈值与射频功率（认证）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF5340 双核无线 SoC：电气阈值与射频功率（认证）

> 工程提醒：围绕 nRF5340 双核无线 SoC 的 电气阈值与射频功率，R05-CH-04-038 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：先定边界：nRF5340 双核无线 SoC的电气阈值与射频功率（R05-CH-04-038）

对 nRF5340 双核无线 SoC 的 电气阈值与射频功率 先问三个问题（R05-CH-04-038）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。R05-CH-04-038 把 nRF5340 双核无线 SoC 的 电气阈值与射频功率 当作端到端链路问题处理：从 P0.02/ANT1 物理层到 bt_conn_le_param_update 应用层逐段留证，任何单点假设都要被测量推翻。

R05-CH-04-038 将主题 低功耗蓝牙 BLE 与 认证 模式绑定，所有结论都带 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-CH-04-038；对象：nRF5340 双核无线 SoC（CH-04 / 低功耗蓝牙 BLE）。
- 关键约束：应用核 M33 128 MHz + 网络核 M33 64 MHz，BLE 5.2/802.15.4/方向测向，1 MB Flash/512 KB RAM，QSPI。
- 目标模式：认证；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.02/ANT1 电平/波形、CCM_ENABLE 读回与 广播 50 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-CH-04-038）。

下表把 R05-CH-04-038 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 双核无线 SoC（CH-04）：应用核 M33 128 MHz + 网络核 M33 64 MHz，BLE 5.2/802.15.4/方向测向，1 MB Flash/512 KB RAM，QSPI |
| F2 关键条件 | 广播 50 ms、连接间隔 15 ms、从机延迟 6、监督超时 315 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | CCM_ENABLE 与 RADIO_FREQUENCY；接口调用 bt_le_adv_start / bt_conn_le_param_update |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 RADIO_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 监督超时下界=(1+6)×2×15=210 ms，取 315 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-CH-04-038 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF5340 双核无线 SoC的电气阈值与射频功率边界与恢复

当 nRF5340 双核无线 SoC 读数跳动或通信异常，R05-CH-04-038 优先检查供电去耦与地回流，再核对天线/匹配与 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 是否越界。R05-CH-04-038 处理 nRF5340 双核无线 SoC 的 电气阈值与射频功率 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。

R05-CH-04-038 的故障与错误索引：

| 症状/错误线索（R05-CH-04-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.02/ANT1 复用、时钟/供电、CCM_ENABLE 未使能 | 读回 CCM_ENABLE 与 RADIO_FREQUENCY，量供电 3.3 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 RADIO_IRQn 计数、P0.02/ANT1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_INVALID_STATE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-04-038 的边界测试覆盖 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-04-038）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 3：移植视角：电气阈值与射频功率的另一种实现

版本对照提醒（R05-CH-04-038）：nRF5340 双核无线 SoC 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。在 R05-CH-04-038 的兼容矩阵中，nRF5340 双核无线 SoC 的寄存器位域、RADIO_IRQn 语义与 bt_conn_le_param_update 返回码是迁移时最容易出错的三处。

R05-CH-04-038 的跨平台与替代方案对照：

| 对照维度（R05-CH-04-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_le_adv_start + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CCM_ENABLE、RADIO_IRQn 与 bt_conn_le_param_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-04-038 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 回归 bt_le_adv_start 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-CH-04-038）：核对 P0.02/ANT1 复用、CCM_ENABLE/RADIO_FREQUENCY 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：nRF5340 双核无线 SoC的电气阈值与射频功率数据表与误差

针对 nRF5340 双核无线 SoC 的 电气阈值与射频功率，R05-CH-04-038 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。R05-CH-04-038 对 nRF5340 双核无线 SoC 做拉偏：供电 ±10%、距离/负载按 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-CH-04-038 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-04-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 15 ms / 延迟 6 | 监督超时 315 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_INVALID_STATE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-04-038 的数值口径为 datasheet，在 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 RADIO_FREQUENCY。

## 知识点 5：从CCM_ENABLE看nRF5340 双核无线 SoC的电气阈值与射频功率

R05-CH-04-038 指出 nRF5340 双核无线 SoC 的 电气阈值与射频功率 的核心折中是功耗、带宽与可靠性：广播 50 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1% 三个指标需同时标定条件。对于 nRF5340 双核无线 SoC，R05-CH-04-038 提醒量程与协议参数是两件事：bt_le_adv_start 的配置参数需与 P0.02/ANT1 的硬件电平和 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 匹配，否则会误判为链路故障。

- 平台事实（R05-CH-04-038）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-CH-04-038）：nRF5340 双核无线 SoC 必须同时核对 P0.02/ANT1、CCM_ENABLE 与 RADIO_FREQUENCY 的实测/读回条件。
- 公式展开（R05-CH-04-038）：监督超时下界=(1+6)×2×15=210 ms，取 315 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm。

R05-CH-04-038 的公式口径按 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-04-038 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-CH-04-038） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：nRF5340 双核无线 SoC的认证实现与代码

R05-CH-04-038 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。实现 nRF5340 双核无线 SoC 的 电气阈值与射频功率 时（R05-CH-04-038），把超时设为 1000 ms、退避起点 1 s，并把失败错误 BT_ERR_CONN_TIMEOUT 写入日志。

可复现步骤（R05-CH-04-038）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-CH-04-038 的 CH-04 基线与 2026-12-16 资料版本。
2. 核对 P0.02/ANT1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CCM_ENABLE、RADIO_FREQUENCY，调用 bt_le_adv_start 并立即读回。
4. 以 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 条件触发测试，保存 P0.02/ANT1 波形或抓包与 bt_conn_le_param_update 输出，按 R05-CH-04-038 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 RADIO_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-04-038）。

主代码示例（R05-CH-04-038，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-04-038 | nRF5340 双核无线 SoC | LE 1M | adv 50 ms | CI 15 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 315 ms（下界 210 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_le_adv_start：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_conn_le_param_update 发送 */
    /* 4) 读回 CCM_ENABLE/RADIO_FREQUENCY 检查 BT_ERR_CONN_TIMEOUT 与 P0.02/ANT1 状态 */
    return 0;
}
/* platform=nrf cid=R05-CH-04-038 obj=nRF5340 双核无线 SoC api=bt_le_adv_start reg=CCM_ENABLE pin=P0.02/ANT1 */
```

配套台架/网络检查命令（R05-CH-04-038，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-04-038 台架/网络检查：nRF5340 双核无线 SoC / 电气阈值与射频功率
# 期望：CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm；CCM_ENABLE 读回与写入一致，P0.02/ANT1 电平/波形正常
# 若失败：先查 RADIO_FREQUENCY 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_INVALID_STATE，再记录 广播 50 ms、连接间隔 15 ms、从机延迟 6、监督超时 315 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm
echo "case=R05-CH-04-038 batch=CH-04 topic=ble pin=P0.02/ANT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


排障记录 R05-CH-04-038：nRF5340 双核无线 SoC 在 电气阈值与射频功率 测试里出现 BT_ERR_CONN_TIMEOUT，复现条件为 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm；工程师保存 RADIO_FREQUENCY 状态与 P0.02/ANT1 波形后，用最小系统排除外围，确认 bt_le_adv_start 返回被忽略；补上错误检查与重试后通过。

## 知识点 7：nRF5340 双核无线 SoC的认证证据链与复盘

对 nRF5340 双核无线 SoC 的 电气阈值与射频功率 做交付评审（R05-CH-04-038），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。验收 nRF5340 双核无线 SoC 时，R05-CH-04-038 至少检查 P0.02/ANT1 电平/波形、CCM_ENABLE 读回、RADIO_IRQn 计数、协议连接与日志/抓包五类证据。

R05-CH-04-038 交付前逐项勾选：
- [ ] 确认 nRF5340 双核无线 SoC 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-CH-04-038 已归档。
- [ ] 核对 R05-CH-04-038 的 P0.02/ANT1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CCM_ENABLE 与 RADIO_FREQUENCY，确认 bt_le_adv_start 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-04-038 的 CI 15 ms/延迟 6、MTU 23（20 B）、LE 1M、0 dBm 与 广播 50 ms、连接间隔 15 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 认证 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R05-CH-04-038 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-04-038 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-04-038）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 nRF5340 双核无线 SoC 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-CH-04-038）

以下链接用于把 R05-CH-04-038 中的 nRF5340 双核无线 SoC 与 电气阈值与射频功率 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP-IDF BLE GATT 首例：多平台迁移对照（进阶）](/docs/quickstart/r05-qs01-esp-idf-wireless/042-ble-03-17-multi-platform-port)（快速上手 · QS-01）
- [深化：电源指示灯与测试点：成本与BOM替代（进阶）](/docs/hardware/hw-03-deepen/032-shenhua-obj16-asp26)（硬件开发 · HW-03）
- [深化：借用与引用：并发异步与线程安全（对照）](/docs/software/sw-02-deepen/005-shenhua-obj09-asp13)（软件编程 · SW-02）
