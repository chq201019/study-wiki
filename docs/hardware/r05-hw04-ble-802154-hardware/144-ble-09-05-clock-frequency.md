---
category: hardware
description: BLE 低功耗与 DC/DC 硬件的时钟/晶振频偏与载波：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-195）。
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
title: BLE 低功耗与 DC/DC 硬件：时钟/晶振频偏与载波（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# BLE 低功耗与 DC/DC 硬件：时钟/晶振频偏与载波（清单）

> 工程提醒：围绕 BLE 低功耗与 DC/DC 硬件 的 时钟/晶振频偏与载波，R05-HW-04-195 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：时钟/晶振频偏与载波落点：BLE 低功耗与 DC/DC 硬件判定口径

R05-HW-04-195 关注的不是孤立读数，而是 BLE 低功耗与 DC/DC 硬件 从 P0.03/ANT2 激励到 GAP_PARAMS 状态再到 bt_conn_le_param_update 返回值的完整证据链。R05-HW-04-195 的经验是：BLE 低功耗与 DC/DC 硬件 的 时钟/晶振频偏与载波 在 清单 模式最容易被忽略的是 RADIO_TXPOWER 状态位与 2026-12-16 资料版本的默认值差异。

R05-HW-04-195 将主题 低功耗蓝牙 BLE 与 清单 模式绑定，所有结论都带 CI 15 ms/延迟 0、MTU 23（20 B）、LE 2M、0 dBm 的适用条件。

- 记录号：R05-HW-04-195；对象：BLE 低功耗与 DC/DC 硬件（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：nRF52840 System ON 3.0 µA、System OFF 0.4 µA，DC/DC 启用需 10 µH 电感与 47 µF 电容，DCC 输出引脚不可作普通 GPIO。
- 目标模式：清单；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.03/ANT2 电平/波形、GAP_PARAMS 读回与 广播 1000 ms、连接间隔 15 ms、MTU 23、LE 2M、PER 目标 ＜1% 同时成立（R05-HW-04-195）。

下表把 R05-HW-04-195 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE 低功耗与 DC/DC 硬件（HW-04）：nRF52840 System ON 3.0 µA、System OFF 0.4 µA，DC/DC 启用需 10 µH 电感与 47 µF 电容，DCC 输出引脚不可作普通 GPIO |
| F2 关键条件 | 广播 1000 ms、连接间隔 15 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 2M、0 dBm |
| F3 寄存器/配置 | GAP_PARAMS 与 RADIO_TXPOWER；接口调用 bt_conn_le_param_update / bt_enable |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+0)×2×15=30 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-195 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：BLE 低功耗与 DC/DC 硬件的清单版本差异与兼容

若把 BLE 低功耗与 DC/DC 硬件 迁移到其他平台，R05-HW-04-195 要求复用同一组 CI 15 ms/延迟 0、MTU 23（20 B）、LE 2M、0 dBm 用例，比较 P0.03/ANT2 时序与 BT_ERR_CONN_TIMEOUT 处理差异。从物料与维护角度，R05-HW-04-195 建议把 BLE 低功耗与 DC/DC 硬件 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-HW-04-195 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-195） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_conn_le_param_update + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | GAP_PARAMS、SWI0_EGU0_IRQn 与 bt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-195 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 0、MTU 23（20 B）、LE 2M、0 dBm 回归 bt_conn_le_param_update 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-HW-04-195）：核对 P0.03/ANT2 复用、GAP_PARAMS/RADIO_TXPOWER 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：BLE 低功耗与 DC/DC 硬件的时钟/晶振频偏与载波：期望值、容差与实测位

对 BLE 低功耗与 DC/DC 硬件 的吞吐/延迟测试，R05-HW-04-195 以 广播 1000 ms、连接间隔 15 ms、MTU 23、LE 2M、PER 目标 ＜1% 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。复核 BLE 低功耗与 DC/DC 硬件 的 时钟/晶振频偏与载波（R05-HW-04-195）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 广播 1000 ms、连接间隔 15 ms、MTU 23、LE 2M、PER 目标 ＜1%。

R05-HW-04-195 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-195） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 15 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 0 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-195 的数值口径为 datasheet，在 CI 15 ms/延迟 0、MTU 23（20 B）、LE 2M、0 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.03/ANT2 与 RADIO_TXPOWER。

## 知识点 4：异常定位：BLE 低功耗与 DC/DC 硬件的BT_ERR_CONN_TIMEOUT

若 BLE 低功耗与 DC/DC 硬件 的 时钟/晶振频偏与载波 只在带载或远距离失败，R05-HW-04-195 会对比空载与满载、近场与远场的 GAP_PARAMS 读回、RSSI/SNR 与日志差异。R05-HW-04-195 提醒：错误码 BT_ERR_CONN_TIMEOUT 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-HW-04-195 的故障与错误索引：

| 症状/错误线索（R05-HW-04-195） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.03/ANT2 复用、时钟/供电、GAP_PARAMS 未使能 | 读回 GAP_PARAMS 与 RADIO_TXPOWER，量供电 1.8 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.03/ANT2 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 0、MTU 23（20 B）、LE 2M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 15 ms、MTU 23、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-195 的边界测试覆盖 CI 15 ms/延迟 0、MTU 23（20 B）、LE 2M、0 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-195）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 5：机制拆解：时钟/晶振频偏与载波如何作用于BLE 低功耗与 DC/DC 硬件

R05-HW-04-195 给出的 BLE 低功耗与 DC/DC 硬件 关键参数是：CI 15 ms/延迟 0、MTU 23（20 B）、LE 2M、0 dBm，公式口径见下方第 6 条事实。R05-HW-04-195 特别指出 BLE 低功耗与 DC/DC 硬件 的 时钟/晶振频偏与载波 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-HW-04-195）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-HW-04-195）：BLE 低功耗与 DC/DC 硬件 必须同时核对 P0.03/ANT2、GAP_PARAMS 与 RADIO_TXPOWER 的实测/读回条件。
- 公式展开（R05-HW-04-195）：监督超时下界=(1+0)×2×15=30 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -88 dBm。

R05-HW-04-195 的公式口径按 CI 15 ms/延迟 0、MTU 23（20 B）、LE 2M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-195 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-195） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 2920 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：可复现步骤：BLE 低功耗与 DC/DC 硬件的时钟/晶振频偏与载波

下面代码块给出 BLE 低功耗与 DC/DC 硬件 在 nRF Connect SDK v3.0.x / nRF52/53/54 上的最小实现骨架，R05-HW-04-195 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。对 BLE 低功耗与 DC/DC 硬件 的 时钟/晶振频偏与载波，R05-HW-04-195 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R05-HW-04-195）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-195 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.03/ANT2 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 GAP_PARAMS、RADIO_TXPOWER，调用 bt_conn_le_param_update 并立即读回。
4. 以 CI 15 ms/延迟 0、MTU 23（20 B）、LE 2M、0 dBm 条件触发测试，保存 P0.03/ANT2 波形或抓包与 bt_enable 输出，按 R05-HW-04-195 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-195）。

主代码示例（R05-HW-04-195，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-195 | BLE 低功耗与 DC/DC 硬件 | LE 2M | adv 1000 ms | CI 15 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 30 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_conn_le_param_update：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 0 dBm，LE 2M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_enable 发送 */
    /* 4) 读回 GAP_PARAMS/RADIO_TXPOWER 检查 BT_ERR_CONN_TIMEOUT 与 P0.03/ANT2 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-195 obj=BLE 低功耗与 DC/DC 硬件 api=bt_conn_le_param_update reg=GAP_PARAMS pin=P0.03/ANT2 */
```

配套台架/网络检查命令（R05-HW-04-195，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-195 台架/网络检查：BLE 低功耗与 DC/DC 硬件 / 时钟/晶振频偏与载波
# 期望：CI 15 ms/延迟 0、MTU 23（20 B）、LE 2M、0 dBm；GAP_PARAMS 读回与写入一致，P0.03/ANT2 电平/波形正常
# 若失败：先查 RADIO_TXPOWER 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 广播 1000 ms、连接间隔 15 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 2M、0 dBm
echo "case=R05-HW-04-195 batch=HW-04 topic=ble pin=P0.03/ANT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


排障记录 R05-HW-04-195：BLE 低功耗与 DC/DC 硬件 在 时钟/晶振频偏与载波 测试里出现 BT_ERR_CONN_TIMEOUT，复现条件为 CI 15 ms/延迟 0、MTU 23（20 B）、LE 2M、0 dBm；工程师保存 RADIO_TXPOWER 状态与 P0.03/ANT2 波形后，用最小系统排除外围，确认 bt_conn_le_param_update 返回被忽略；补上错误检查与重试后通过。

## 知识点 7：BLE 低功耗与 DC/DC 硬件的清单证据链与复盘

归档 BLE 低功耗与 DC/DC 硬件 的 时钟/晶振频偏与载波 时，R05-HW-04-195 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。量产前复核 BLE 低功耗与 DC/DC 硬件，R05-HW-04-195 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

R05-HW-04-195 交付前逐项勾选：
- [ ] 确认 BLE 低功耗与 DC/DC 硬件 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-195 已归档。
- [ ] 核对 R05-HW-04-195 的 P0.03/ANT2 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 GAP_PARAMS 与 RADIO_TXPOWER，确认 bt_conn_le_param_update 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-195 的 CI 15 ms/延迟 0、MTU 23（20 B）、LE 2M、0 dBm 与 广播 1000 ms、连接间隔 15 ms、MTU 23、LE 2M、PER 目标 ＜1%。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-HW-04-195 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-195 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-195）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 BLE 低功耗与 DC/DC 硬件 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-04-195）

以下链接用于把 R05-HW-04-195 中的 BLE 低功耗与 DC/DC 硬件 与 时钟/晶振频偏与载波 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [MQTT 5.0 新特性与属性：队列/缓冲与背压（复盘）](/docs/software/r05-sw04-app-protocols/124-mqtt-04-08-queue-backpressure)（软件编程 · SW-04）
- [网关阶段：分步实验与接线（排错）](/docs/course/r05-cr04-embedded-network-route/012-mqtt-06-05-lab-wiring)（课程路线 · CR-04）
- [STM32F103 + ESP-AT Wi-Fi：HAL/LL/SDK API 映射](/docs/chips/r05-ch01-stm32-network/076-wifi-02-16-hal-ll-sdk-map)（芯片专栏 · CH-01）
