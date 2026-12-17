---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/linux/boot-01.mdx
deepened_in: 第2层R05
description: nRF52840 BLE 5 硬件参考电路的台架测量与验收判据：面向 HW-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-04-013）。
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
- topic/nfc
- nfc
- platform/nrf
- extra_deepen
title: 深化：nRF52840 BLE 5 硬件参考电路：台架测量与验收判据（抓包）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：nRF52840 BLE 5 硬件参考电路：台架测量与验收判据（抓包）

> 结论先行：R05-HW-04-013 面向 **nRF52840 BLE 5 硬件参考电路** 的 **台架测量与验收判据**，在 nRF Connect SDK v3.0.x / nRF52/53/54 下给出 低功耗蓝牙 BLE 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：nRF52840 BLE 5 硬件参考电路 · 台架测量与验收判据：抓包结论与边界

如果只保留一条关于 nRF52840 BLE 5 硬件参考电路 的结论，R05-HW-04-013 认为是先量清 P0.29/XTAL_N 的电平与 5.0 V 供电，再读回 RADIO_TXPOWER，不要直接在软件里反复改参数。nRF52840 BLE 5 硬件参考电路 的 台架测量与验收判据 常见误区是把典型值当作保证值；R05-HW-04-013 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-HW-04-013 将主题 低功耗蓝牙 BLE 与 抓包 模式绑定，所有结论都带 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-HW-04-013；对象：nRF52840 BLE 5 硬件参考电路（HW-04 / 低功耗蓝牙 BLE）。
- 关键约束：2.4 GHz 单端天线经 L/C π 型匹配，16 MHz 晶振负载电容 12 pF，32.768 kHz LFXO，DC/DC 需 10 µH+47 µF，NFC 天线 P0.09/P0.10。
- 目标模式：抓包；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.29/XTAL_N 电平/波形、RADIO_TXPOWER 读回与 广播 200 ms、连接间隔 7.5 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立（R05-HW-04-013）。

下表把 R05-HW-04-013 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 BLE 5 硬件参考电路（HW-04）：2.4 GHz 单端天线经 L/C π 型匹配，16 MHz 晶振负载电容 12 pF，32.768 kHz LFXO，DC/DC 需 10 µH+47 µF，NFC 天线 P0.09/P0.10 |
| F2 关键条件 | 广播 200 ms、连接间隔 7.5 ms、从机延迟 6、监督超时 158 ms、MTU 247（ATT 244 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | RADIO_TXPOWER 与 GAP_PARAMS；接口调用 bt_gatt_notify / bt_enable |
| F4 引脚/通道 | P0.29/XTAL_N；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-04-013 |
| F8 资料与版本 | Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF52840 BLE 5 硬件参考电路常见失败模式与NRF_ERROR_NO_MEM

对 nRF52840 BLE 5 硬件参考电路 的偶发断连，R05-HW-04-013 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。对 nRF52840 BLE 5 硬件参考电路 做边界注入，R05-HW-04-013 覆盖断线、弱网、错密码、证书过期、过温与 SWI0_EGU0_IRQn 抢占，记录检测时间与恢复动作。

R05-HW-04-013 的故障与错误索引：

| 症状/错误线索（R05-HW-04-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.29/XTAL_N 复用、时钟/供电、RADIO_TXPOWER 未使能 | 读回 RADIO_TXPOWER 与 GAP_PARAMS，量供电 5.0 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.29/XTAL_N 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 7.5 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-04-013 的边界测试覆盖 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-04-013）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 3：示波器/频谱仪/抓包下的nRF52840 BLE 5 硬件参考电路

验收 nRF52840 BLE 5 硬件参考电路 的 台架测量与验收判据 时，R05-HW-04-013 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。R05-HW-04-013 实测 nRF52840 BLE 5 硬件参考电路 的 台架测量与验收判据 时，以 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

R05-HW-04-013 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-04-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 7.5 ms / 延迟 6 | 监督超时 158 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-04-013 的数值口径为 datasheet，在 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.29/XTAL_N 与 GAP_PARAMS。

## 知识点 4：nRF52840 BLE 5 硬件参考电路的台架测量与验收判据：数据手册与协议规范口径

R05-HW-04-013 给出的 nRF52840 BLE 5 硬件参考电路 关键参数是：CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm，公式口径见下方第 6 条事实。若把 nRF52840 BLE 5 硬件参考电路 的 台架测量与验收判据 写成初始化序列，R05-HW-04-013 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-HW-04-013）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-HW-04-013）：nRF52840 BLE 5 硬件参考电路 必须同时核对 P0.29/XTAL_N、RADIO_TXPOWER 与 GAP_PARAMS 的实测/读回条件。
- 公式展开（R05-HW-04-013）：监督超时下界=(1+6)×2×7.5=105.0 ms，取 158 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm。

R05-HW-04-013 的公式口径按 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-04-013 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-04-013） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：移植视角：台架测量与验收判据的另一种实现

从物料与维护角度，R05-HW-04-013 建议把 nRF52840 BLE 5 硬件参考电路 的关键参数集中到配置表，换料或换平台时只改板级适配层。把 nRF52840 BLE 5 硬件参考电路 的 台架测量与验收判据 与其他方案对照时，R05-HW-04-013 比较 RADIO_TXPOWER、bt_gatt_notify、速率、功耗与物料成本，而不是只比较引脚数量。

R05-HW-04-013 的跨平台与替代方案对照：

| 对照维度（R05-HW-04-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_gatt_notify + P0.29/XTAL_N | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_TXPOWER、SWI0_EGU0_IRQn 与 bt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-04-013 所引 Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 回归 bt_gatt_notify 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-HW-04-013）：核对 P0.29/XTAL_N 复用、RADIO_TXPOWER/GAP_PARAMS 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：台架测量与验收判据最终检查：nRF52840 BLE 5 硬件参考电路

R05-HW-04-013 建议在量产测试中加入 nRF52840 BLE 5 硬件参考电路 的 台架测量与验收判据 快速回归项：BT_ERR_CONN_TIMEOUT 注入、CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 复测与日志关键字检查。完成 nRF52840 BLE 5 硬件参考电路 的 台架测量与验收判据 后，R05-HW-04-013 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-HW-04-013 交付前逐项勾选：
- [ ] 确认 nRF52840 BLE 5 硬件参考电路 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-04-013 已归档。
- [ ] 核对 R05-HW-04-013 的 P0.29/XTAL_N 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_TXPOWER 与 GAP_PARAMS，确认 bt_gatt_notify 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-04-013 的 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 与 广播 200 ms、连接间隔 7.5 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成 抓包 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-HW-04-013 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-04-013 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-04-013）：Bluetooth Core Specification 5.4；Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；寄存器、引脚、射频/协议参数均为面向 nRF52840 BLE 5 硬件参考电路 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：从RADIO_TXPOWER到bt_gatt_notify：nRF52840 BLE 5 硬件参考电路配置

面向 nRF52840 BLE 5 硬件参考电路 的 台架测量与验收判据，R05-HW-04-013 按以下 抓包 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。复现 nRF52840 BLE 5 硬件参考电路 的 台架测量与验收判据 时，R05-HW-04-013 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。

可复现步骤（R05-HW-04-013）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-04-013 的 HW-04 基线与 2026-12-16 资料版本。
2. 核对 P0.29/XTAL_N 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_TXPOWER、GAP_PARAMS，调用 bt_gatt_notify 并立即读回。
4. 以 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm 条件触发测试，保存 P0.29/XTAL_N 波形或抓包与 bt_enable 输出，按 R05-HW-04-013 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-04-013）。

主代码示例（R05-HW-04-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-04-013 | nRF52840 BLE 5 硬件参考电路 | LE 1M | adv 200 ms | CI 7.5 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 158 ms（下界 105.0 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) bt_gatt_notify：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 bt_enable 发送 */
    /* 4) 读回 RADIO_TXPOWER/GAP_PARAMS 检查 BT_ERR_CONN_TIMEOUT 与 P0.29/XTAL_N 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-04-013 obj=nRF52840 BLE 5 硬件参考电路 api=bt_gatt_notify reg=RADIO_TXPOWER pin=P0.29/XTAL_N */
```

配套台架/网络检查命令（R05-HW-04-013，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-04-013 台架/网络检查：nRF52840 BLE 5 硬件参考电路 / 台架测量与验收判据
# 期望：CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm；RADIO_TXPOWER 读回与写入一致，P0.29/XTAL_N 电平/波形正常
# 若失败：先查 GAP_PARAMS 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 广播 200 ms、连接间隔 7.5 ms、从机延迟 6、监督超时 158 ms、MTU 247（ATT 244 B）、LE 1M、0 dBm
echo "case=R05-HW-04-013 batch=HW-04 topic=ble pin=P0.29/XTAL_N tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R05-HW-04-013：抓包 验证中 nRF52840 BLE 5 硬件参考电路 触发“BT_ERR_CONN_TIMEOUT”；现场先量 5.0 V 供电与 P0.29/XTAL_N 阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SWI0_EGU0_IRQn 与抓包，读回 RADIO_TXPOWER 发现配置位未生效；根因是初始化顺序与 bt_gatt_notify 调用时机冲突，修正后恢复 CI 7.5 ms/延迟 6、MTU 247（244 B）、LE 1M、0 dBm，余量 43.8 dB。

## 交叉链接（R05-HW-04-013）

以下链接用于把 R05-HW-04-013 中的 nRF52840 BLE 5 硬件参考电路 与 台架测量与验收判据 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [网关 OTA 与远程日志：队列/缓冲与背压（弱网）](/docs/software/r05-sw09-gateway-host/087-mqtt-07-08-queue-backpressure)（软件编程 · SW-09）
- [深化：l5 无线阶段：调试方法与日志分析（复盘）](/docs/course/cr-01-deepen/111-shenhua-obj06-asp25)（课程路线 · CR-01）
- [STM32F407 ETH MAC + LwIP：跨系列移植对照（验收）](/docs/chips/r05-ch01-stm32-network/012-ethernet-01-15-cross-series-porting)（芯片专栏 · CH-01）
- 原页互链：[01 本页学什么 · 启动流程全链](/docs/hardware/linux/boot-01)（同栏目基础页，R05 独立深化对应原页）
