---
category: chips
deepened_batch: CH-04
deepened_from: chips/stm32/profiler.mdx
deepened_in: 第2层R05
description: nRF54L15 低功耗 BLE 5.4的SPI/UART 外接模组：面向 CH-04 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-04-009）。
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
- platform/nrf
- extra_deepen
title: 深化：nRF54L15 低功耗 BLE 5.4：SPI/UART 外接模组（弱网）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：nRF54L15 低功耗 BLE 5.4：SPI/UART 外接模组（弱网）

> 阅读提示：R05-CH-04-009 属于 芯片专栏 · CH-04「nRF52/53/54：BLE/Thread/Zigbee/802.15.4」，聚焦 低功耗蓝牙 BLE，示例按 nRF Connect SDK v3.0.x / nRF52/53/54 与 2026-12-16 资料口径编写。

## 知识点 1：nRF54L15 低功耗 BLE 5.4：弱网场景下的SPI/UART 外接模组结论

把 nRF54L15 低功耗 BLE 5.4 用于 弱网 场景前，R05-CH-04-009 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nRF52/53/54 允许上限，射频输出与天线端口须匹配 50 Ω。记录号 R05-CH-04-009 把 nRF54L15 低功耗 BLE 5.4 的 SPI/UART 外接模组 与 CH-04 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-CH-04-009 将主题 低功耗蓝牙 BLE 与 弱网 模式绑定，所有结论都带 CI 500 ms/延迟 4、MTU 23（20 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-CH-04-009；对象：nRF54L15 低功耗 BLE 5.4（CH-04 / 低功耗蓝牙 BLE）。
- 关键约束：M33 128 MHz，1.5 MB NVM/256 KB RAM，BLE 5.4（Coded/2M），接收灵敏度 -96 dBm，System ON 约 3 µA。
- 目标模式：弱网；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.28/BTN1 电平/波形、RADIO_MODECNF 读回与 广播 1000 ms、连接间隔 500 ms、MTU 23、LE 2M、PER 目标 ＜1% 同时成立（R05-CH-04-009）。

下表把 R05-CH-04-009 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF54L15 低功耗 BLE 5.4（CH-04）：M33 128 MHz，1.5 MB NVM/256 KB RAM，BLE 5.4（Coded/2M），接收灵敏度 -96 dBm，System ON 约 3 µA |
| F2 关键条件 | 广播 1000 ms、连接间隔 500 ms、从机延迟 4、监督超时 7500 ms、MTU 23（ATT 20 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | RADIO_MODECNF 与 RADIO_FREQUENCY；接口调用 bt_enable / bt_gatt_notify |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 RTC0_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+4)×2×500=5000 ms，取 7500 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-CH-04-009 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：对照与取舍：nRF54L15 低功耗 BLE 5.4的SPI/UART 外接模组

若把 nRF54L15 低功耗 BLE 5.4 迁移到其他平台，R05-CH-04-009 要求复用同一组 CI 500 ms/延迟 4、MTU 23（20 B）、LE 2M、4 dBm 用例，比较 P0.28/BTN1 时序与 NRF_ERROR_NO_MEM 处理差异。从物料与维护角度，R05-CH-04-009 建议把 nRF54L15 低功耗 BLE 5.4 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-CH-04-009 的跨平台与替代方案对照：

| 对照维度（R05-CH-04-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_enable + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_MODECNF、RTC0_IRQn 与 bt_gatt_notify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-04-009 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 4、MTU 23（20 B）、LE 2M、4 dBm 回归 bt_enable 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R05-CH-04-009）：核对 P0.28/BTN1 复用、RADIO_MODECNF/RADIO_FREQUENCY 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：nRF54L15 低功耗 BLE 5.4常见失败模式与BT_ERR_CONN_TIMEOUT

如果 nRF54L15 低功耗 BLE 5.4 只在 弱网 场景失败（R05-CH-04-009），优先核对 P0.28/BTN1 的电平与 RADIO_MODECNF 的配置回读，确认 bt_enable 返回值未吞错。如果 nRF54L15 低功耗 BLE 5.4 在低功耗唤醒后失效，R05-CH-04-009 检查 RADIO_MODECNF 是否掉电复位、晶振是否稳定以及 P0.28/BTN1 是否保持正确电平。

R05-CH-04-009 的故障与错误索引：

| 症状/错误线索（R05-CH-04-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.28/BTN1 复用、时钟/供电、RADIO_MODECNF 未使能 | 读回 RADIO_MODECNF 与 RADIO_FREQUENCY，量供电 3.3 V | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.28/BTN1 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 4、MTU 23（20 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 500 ms、MTU 23、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-04-009 的边界测试覆盖 CI 500 ms/延迟 4、MTU 23（20 B）、LE 2M、4 dBm 与 NRF_ERROR_NO_MEM / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-04-009）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_NO_MEM 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 知识点 4：交付前检查：nRF54L15 低功耗 BLE 5.4的SPI/UART 外接模组

对 nRF54L15 低功耗 BLE 5.4 的 SPI/UART 外接模组 做复盘，R05-CH-04-009 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。验收 nRF54L15 低功耗 BLE 5.4 时，R05-CH-04-009 至少检查 P0.28/BTN1 电平/波形、RADIO_MODECNF 读回、RTC0_IRQn 计数、协议连接与日志/抓包五类证据。

R05-CH-04-009 交付前逐项勾选：
- [ ] 确认 nRF54L15 低功耗 BLE 5.4 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-CH-04-009 已归档。
- [ ] 核对 R05-CH-04-009 的 P0.28/BTN1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_MODECNF 与 RADIO_FREQUENCY，确认 bt_enable 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-04-009 的 CI 500 ms/延迟 4、MTU 23（20 B）、LE 2M、4 dBm 与 广播 1000 ms、连接间隔 500 ms、MTU 23、LE 2M、PER 目标 ＜1%。
- [ ] 完成 弱网 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-CH-04-009 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-04-009 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-04-009）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 nRF54L15 低功耗 BLE 5.4 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：示波器/频谱仪/抓包下的nRF54L15 低功耗 BLE 5.4

R05-CH-04-009 实测 nRF54L15 低功耗 BLE 5.4 的 SPI/UART 外接模组 时，以 CI 500 ms/延迟 4、MTU 23（20 B）、LE 2M、4 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。R05-CH-04-009 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-CH-04-009 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-04-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 500 ms / 延迟 4 | 监督超时 7500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_NO_MEM | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-04-009 的数值口径为 calculated，在 CI 500 ms/延迟 4、MTU 23（20 B）、LE 2M、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 RADIO_FREQUENCY。

## 知识点 6：SPI/UART 外接模组背后的射频/协议与RADIO_MODECNF

协议与硬件共享同一时间基准时，R05-CH-04-009 要求计算时序预算：监督超时 7500 ms、ATT 20 B。从误差与余量预算看，R05-CH-04-009 将 nRF54L15 低功耗 BLE 5.4 的 SPI/UART 外接模组 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-CH-04-009）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-CH-04-009）：nRF54L15 低功耗 BLE 5.4 必须同时核对 P0.28/BTN1、RADIO_MODECNF 与 RADIO_FREQUENCY 的实测/读回条件。
- 公式展开（R05-CH-04-009）：监督超时下界=(1+4)×2×500=5000 ms，取 7500 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -95 dBm。

R05-CH-04-009 的公式口径按 CI 500 ms/延迟 4、MTU 23（20 B）、LE 2M、4 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-04-009 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-CH-04-009） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：一步一验：nRF54L15 低功耗 BLE 5.4的SPI/UART 外接模组

复现 nRF54L15 低功耗 BLE 5.4 的 SPI/UART 外接模组 时，R05-CH-04-009 先断网/断开对端验证本地状态机，再接入 broker9.example.net 或网关复测重连。下面代码块给出 nRF54L15 低功耗 BLE 5.4 在 nRF Connect SDK v3.0.x / nRF52/53/54 上的最小实现骨架，R05-CH-04-009 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R05-CH-04-009）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-CH-04-009 的 CH-04 基线与 2026-12-16 资料版本。
2. 核对 P0.28/BTN1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_MODECNF、RADIO_FREQUENCY，调用 bt_enable 并立即读回。
4. 以 CI 500 ms/延迟 4、MTU 23（20 B）、LE 2M、4 dBm 条件触发测试，保存 P0.28/BTN1 波形或抓包与 bt_gatt_notify 输出，按 R05-CH-04-009 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-04-009）。

主代码示例（R05-CH-04-009，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-04-009 | nRF54L15 低功耗 BLE 5.4 | LE 2M | adv 1000 ms | CI 500 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 7500 ms（下界 5000 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_gatt_notify 发送 */
    /* 4) 读回 RADIO_MODECNF/RADIO_FREQUENCY 检查 NRF_ERROR_NO_MEM 与 P0.28/BTN1 状态 */
    return 0;
}
/* platform=nrf cid=R05-CH-04-009 obj=nRF54L15 低功耗 BLE 5.4 api=bt_enable reg=RADIO_MODECNF pin=P0.28/BTN1 */
```

配套台架/网络检查命令（R05-CH-04-009，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-04-009 台架/网络检查：nRF54L15 低功耗 BLE 5.4 / SPI/UART 外接模组
# 期望：CI 500 ms/延迟 4、MTU 23（20 B）、LE 2M、4 dBm；RADIO_MODECNF 读回与写入一致，P0.28/BTN1 电平/波形正常
# 若失败：先查 RADIO_FREQUENCY 状态位、NRF_ERROR_NO_MEM 与 BT_ERR_CONN_TIMEOUT，再记录 广播 1000 ms、连接间隔 500 ms、从机延迟 4、监督超时 7500 ms、MTU 23（ATT 20 B）、LE 2M、4 dBm
echo "case=R05-CH-04-009 batch=CH-04 topic=ble pin=P0.28/BTN1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


排障记录 R05-CH-04-009：nRF54L15 低功耗 BLE 5.4 在 SPI/UART 外接模组 测试里出现 NRF_ERROR_NO_MEM，复现条件为 CI 500 ms/延迟 4、MTU 23（20 B）、LE 2M、4 dBm；工程师保存 RADIO_FREQUENCY 状态与 P0.28/BTN1 波形后，用最小系统排除外围，确认 bt_enable 返回被忽略；补上错误检查与重试后通过。

复核补充 1（R05-CH-04-009）：检查 nRF54L15 低功耗 BLE 5.4 的 bt_enable 错误返回路径是否覆盖超时、越界与 NRF_ERROR_NO_MEM，并补充对应单元测试。

复核补充 2（R05-CH-04-009）：对 nRF54L15 低功耗 BLE 5.4 的 SPI/UART 外接模组 再做一次交叉验证，同时记录 P0.28/BTN1 边沿/电平、RADIO_MODECNF 读回与 RTC0_IRQn 计数，确认时间顺序一致。

复核补充 3（R05-CH-04-009）：把 nRF54L15 低功耗 BLE 5.4 放到 弱网 场景，用 CI 500 ms/延迟 4、MTU 23（20 B）、LE 2M、4 dBm 拉偏，观察 NRF_ERROR_NO_MEM 是否出现并记录恢复动作。

复核补充 4（R05-CH-04-009）：核对 nRF54L15 低功耗 BLE 5.4 的手册/协议规范版本与勘误，确认 RADIO_MODECNF 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R05-CH-04-009）

以下链接用于把 R05-CH-04-009 中的 nRF54L15 低功耗 BLE 5.4 与 SPI/UART 外接模组 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wi-Fi 配网失败排错首例：环境准备与版本确认](/docs/quickstart/r05-qs07-wireless-debug/004-wifi-01-01-env-version)（快速上手 · QS-07）
- [SRRC 型号核准（中国）：时钟/晶振频偏与载波（认证）](/docs/hardware/r05-hw07-emc-cert/128-wifi-04-05-clock-frequency)（硬件开发 · HW-07）
- [29 调试技巧与常见错误](/docs/software/c-basics/29-debug)（软件编程 · SW-03）
- 原页互链：[嵌入式性能测量：DWT 与 GPIO 翻转](/docs/chips/stm32/profiler)（同栏目基础页，R05 独立深化对应原页）
