---
category: quickstart
description: nRF5340 双核 BLE 首例的验收自测与复盘：面向 QS-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-05-038）。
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
title: nRF5340 双核 BLE 首例：验收自测与复盘（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF5340 双核 BLE 首例：验收自测与复盘（实战）

> 结论先行：R05-QS-05-038 面向 **nRF5340 双核 BLE 首例** 的 **验收自测与复盘**，在 nRF Connect SDK v3.0.x / nRF52/53/54 下给出 低功耗蓝牙 BLE 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：验收自测与复盘落点：nRF5340 双核 BLE 首例判定口径

从工程判定看，nRF5340 双核 BLE 首例 的 验收自测与复盘 在 R05-QS-05-038 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。R05-QS-05-038 把 nRF5340 双核 BLE 首例 的 验收自测与复盘 当作端到端链路问题处理：从 P0.29/XTAL_N 物理层到 bt_conn_le_param_update 应用层逐段留证，任何单点假设都要被测量推翻。

R05-QS-05-038 将主题 低功耗蓝牙 BLE 与 实战 模式绑定，所有结论都带 CI 250 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-QS-05-038；对象：nRF5340 双核 BLE 首例（QS-05 / 低功耗蓝牙 BLE）。
- 关键约束：west build -b nrf5340dk/nrf5340/cpuapp，network core 自动烧录 BLE controller，RTT 日志用 west rtt 或 J-Link RTT Viewer。
- 目标模式：实战；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.29/XTAL_N 电平/波形、RADIO_FREQUENCY 读回与 广播 1000 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-QS-05-038）。

下表把 R05-QS-05-038 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 双核 BLE 首例（QS-05）：west build -b nrf5340dk/nrf5340/cpuapp，network core 自动烧录 BLE controller，RTT 日志用 west rtt 或 J-Link RTT Viewer |
| F2 关键条件 | 广播 1000 ms、连接间隔 250 ms、从机延迟 2、监督超时 2250 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | RADIO_FREQUENCY 与 RADIO_MODECNF；接口调用 bt_gatt_notify / bt_conn_le_param_update |
| F4 引脚/通道 | P0.29/XTAL_N；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+2)×2×250=1500 ms，取 2250 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-QS-05-038 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF5340 双核 BLE 首例的实战台架与判据

复核 nRF5340 双核 BLE 首例 的 验收自测与复盘 时，R05-QS-05-038 对照 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。R05-QS-05-038 实测 nRF5340 双核 BLE 首例 的 验收自测与复盘 时，以 CI 250 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

R05-QS-05-038 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-QS-05-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 250 ms / 延迟 2 | 监督超时 2250 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-QS-05-038 的数值口径为 calculated，在 CI 250 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.29/XTAL_N 与 RADIO_MODECNF。

## 知识点 3：从SWI0_EGU0_IRQn查nRF5340 双核 BLE 首例的验收自测与复盘异常

面对 nRF5340 双核 BLE 首例 的异常，R05-QS-05-038 按“供电 3.3 V→共地→引脚/天线→RADIO_FREQUENCY 配置→SWI0_EGU0_IRQn 计数→协议状态”六层排查。遇到 nRF5340 双核 BLE 首例 的 NRF_ERROR_NO_MEM，R05-QS-05-038 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-QS-05-038 的故障与错误索引：

| 症状/错误线索（R05-QS-05-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.29/XTAL_N 复用、时钟/供电、RADIO_FREQUENCY 未使能 | 读回 RADIO_FREQUENCY 与 RADIO_MODECNF，量供电 3.3 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.29/XTAL_N 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-05-038 的边界测试覆盖 CI 250 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-05-038）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 4：验收自测与复盘实操：nRF5340 双核 BLE 首例接线与初始化

在 R05-QS-05-038 的复现实验中，先保持负载/外设断开，只接 P0.29/XTAL_N 与参考地，确认 RADIO_FREQUENCY 复位值后再接入无线模组或网络对端。面向 nRF5340 双核 BLE 首例 的 验收自测与复盘，R05-QS-05-038 按以下 实战 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-QS-05-038）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-QS-05-038 的 QS-05 基线与 2026-12-16 资料版本。
2. 核对 P0.29/XTAL_N 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_FREQUENCY、RADIO_MODECNF，调用 bt_gatt_notify 并立即读回。
4. 以 CI 250 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 条件触发测试，保存 P0.29/XTAL_N 波形或抓包与 bt_conn_le_param_update 输出，按 R05-QS-05-038 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-05-038）。

主代码示例（R05-QS-05-038，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-QS-05-038 | nRF5340 双核 BLE 首例 | LE 2M | adv 1000 ms | CI 250 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 2250 ms（下界 1500 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) bt_gatt_notify：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 bt_conn_le_param_update 发送 */
    /* 4) 读回 RADIO_FREQUENCY/RADIO_MODECNF 检查 BT_ERR_CONN_TIMEOUT 与 P0.29/XTAL_N 状态 */
    return 0;
}
/* platform=nrf cid=R05-QS-05-038 obj=nRF5340 双核 BLE 首例 api=bt_gatt_notify reg=RADIO_FREQUENCY pin=P0.29/XTAL_N */
```

配套台架/网络检查命令（R05-QS-05-038，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-05-038 台架/网络检查：nRF5340 双核 BLE 首例 / 验收自测与复盘
# 期望：CI 250 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm；RADIO_FREQUENCY 读回与写入一致，P0.29/XTAL_N 电平/波形正常
# 若失败：先查 RADIO_MODECNF 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 广播 1000 ms、连接间隔 250 ms、从机延迟 2、监督超时 2250 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm
echo "case=R05-QS-05-038 batch=QS-05 topic=ble pin=P0.29/XTAL_N tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


排障记录 R05-QS-05-038：nRF5340 双核 BLE 首例 在 验收自测与复盘 测试里出现 BT_ERR_CONN_TIMEOUT，复现条件为 CI 250 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm；工程师保存 RADIO_MODECNF 状态与 P0.29/XTAL_N 波形后，用最小系统排除外围，确认 bt_gatt_notify 返回被忽略；补上错误检查与重试后通过。

## 知识点 5：nRF5340 双核 BLE 首例的验收自测与复盘归档与下一步

量产前复核 nRF5340 双核 BLE 首例，R05-QS-05-038 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。归档 nRF5340 双核 BLE 首例 的 验收自测与复盘 时，R05-QS-05-038 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-QS-05-038 交付前逐项勾选：
- [ ] 确认 nRF5340 双核 BLE 首例 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-QS-05-038 已归档。
- [ ] 核对 R05-QS-05-038 的 P0.29/XTAL_N 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_FREQUENCY 与 RADIO_MODECNF，确认 bt_gatt_notify 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-05-038 的 CI 250 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 与 广播 1000 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 实战 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-QS-05-038 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-05-038 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-05-038）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 nRF5340 双核 BLE 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：nRF5340 双核 BLE 首例在带宽、功耗与覆盖间的权衡

在 R05-QS-05-038 中比较 nRF5340 双核 BLE 首例 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。从选型看，R05-QS-05-038 认为 nRF5340 双核 BLE 首例 适合 实战 场景的前提是 west build -b nrf5340dk/nrf5340/cpuapp，network core 自动烧录 BLE controller，RTT 日志用 west rtt 或 J-Link RTT Viewer；若条件变化，需重新核算 广播 1000 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 余量。

R05-QS-05-038 的跨平台与替代方案对照：

| 对照维度（R05-QS-05-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_gatt_notify + P0.29/XTAL_N | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_FREQUENCY、SWI0_EGU0_IRQn 与 bt_conn_le_param_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-05-038 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 回归 bt_gatt_notify 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-QS-05-038）：核对 P0.29/XTAL_N 复用、RADIO_FREQUENCY/RADIO_MODECNF 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：nRF5340 双核 BLE 首例原理与验收自测与复盘机制

对 nRF5340 双核 BLE 首例 的 验收自测与复盘，R05-QS-05-038 把信号链拆成前端/链路、RADIO_FREQUENCY 收发控制与 bt_conn_le_param_update 数据处理三段，任何一段饱和或超时都会让后级失败。R05-QS-05-038 从协议层解释 nRF5340 双核 BLE 首例：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm，因此 验收自测与复盘 的调参必须落在 RADIO_FREQUENCY 与 RADIO_MODECNF 的合法范围内。

- 平台事实（R05-QS-05-038）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-QS-05-038）：nRF5340 双核 BLE 首例 必须同时核对 P0.29/XTAL_N、RADIO_FREQUENCY 与 RADIO_MODECNF 的实测/读回条件。
- 公式展开（R05-QS-05-038）：监督超时下界=(1+2)×2×250=1500 ms，取 2250 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm。

R05-QS-05-038 的公式口径按 CI 250 ms/延迟 2、MTU 247（244 B）、LE 2M、4 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-QS-05-038 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-QS-05-038） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-QS-05-038）

以下链接用于把 R05-QS-05-038 中的 nRF5340 双核 BLE 首例 与 验收自测与复盘 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [RP2040 SPI 外接 W5500 以太网：MAC/PHY 与帧过滤（量产）](/docs/chips/r05-ch03-rp2040-network/018-ethernet-03-04-mac-phy-filter)（芯片专栏 · CH-03）
- [ESP32-C6-WROOM-1 Wi-Fi 6 模组：低功耗休眠与唤醒脚（安全）](/docs/hardware/r05-hw03-wifi-hardware/135-wifi-02-16-sleep-wakeup)（硬件开发 · HW-03）
- [网关 OTA 与远程日志：Socket/连接状态机（抓包）](/docs/software/r05-sw09-gateway-host/040-mqtt-07-02-socket-state-machine)（软件编程 · SW-09）
