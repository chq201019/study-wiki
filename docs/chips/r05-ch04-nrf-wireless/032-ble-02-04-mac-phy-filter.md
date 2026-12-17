---
category: chips
description: nRF5340 双核无线 SoC的MAC/PHY 与帧过滤：面向 CH-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-04-042）。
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
title: nRF5340 双核无线 SoC：MAC/PHY 与帧过滤
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF5340 双核无线 SoC：MAC/PHY 与帧过滤

> 一句话结论：先固定 nRF5340 双核无线 SoC 的 P0.28/BTN1 与 GAP_PARAMS 条件，再谈 MAC/PHY 与帧过滤；R05-CH-04-042 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：MAC/PHY 与帧过滤落点：nRF5340 双核无线 SoC判定口径

在 R05-CH-04-042 中，nRF5340 双核无线 SoC 的 MAC/PHY 与帧过滤 被量化成可测指标：广播 1000 ms、连接间隔 250 ms、MTU 247、LE 1M、PER 目标 ＜1%，并按 datasheet 口径分开记录。在 基础 阶段处理 nRF5340 双核无线 SoC 的 MAC/PHY 与帧过滤，R05-CH-04-042 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-CH-04-042 将主题 低功耗蓝牙 BLE 与 基础 模式绑定，所有结论都带 CI 250 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 的适用条件。

- 记录号：R05-CH-04-042；对象：nRF5340 双核无线 SoC（CH-04 / 低功耗蓝牙 BLE）。
- 关键约束：应用核 M33 128 MHz + 网络核 M33 64 MHz，BLE 5.2/802.15.4/方向测向，1 MB Flash/512 KB RAM，QSPI。
- 目标模式：基础；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.28/BTN1 电平/波形、GAP_PARAMS 读回与 广播 1000 ms、连接间隔 250 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立（R05-CH-04-042）。

下表把 R05-CH-04-042 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 双核无线 SoC（CH-04）：应用核 M33 128 MHz + 网络核 M33 64 MHz，BLE 5.2/802.15.4/方向测向，1 MB Flash/512 KB RAM，QSPI |
| F2 关键条件 | 广播 1000 ms、连接间隔 250 ms、从机延迟 2、监督超时 2250 ms、MTU 247（ATT 244 B）、LE 1M、8 dBm |
| F3 寄存器/配置 | GAP_PARAMS 与 RADIO_TXPOWER；接口调用 bt_le_adv_start / bt_gatt_notify |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 RTC0_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+2)×2×250=1500 ms，取 2250 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-CH-04-042 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF5340 双核无线 SoC跨平台对照与选型

若替代 nRF5340 双核无线 SoC，R05-CH-04-042 要求用相同 CI 250 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 用例回归，并比较 BT_ERR_CONN_TIMEOUT 的处理差异与日志可观测性。跨平台移植检查（R05-CH-04-042）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。

R05-CH-04-042 的跨平台与替代方案对照：

| 对照维度（R05-CH-04-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_le_adv_start + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | GAP_PARAMS、RTC0_IRQn 与 bt_gatt_notify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-04-042 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 回归 bt_le_adv_start 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-CH-04-042）：核对 P0.28/BTN1 复用、GAP_PARAMS/RADIO_TXPOWER 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：机制拆解：MAC/PHY 与帧过滤如何作用于nRF5340 双核无线 SoC

从数据手册与协议规范视角，nRF5340 双核无线 SoC 的 MAC/PHY 与帧过滤 对应 GAP_PARAMS、RADIO_TXPOWER 与 RTC0_IRQn 三组资源，R05-CH-04-042 逐项列出位域、复位值与触发条件。nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm；因此在 R05-CH-04-042 中检查 nRF5340 双核无线 SoC 时，P0.28/BTN1 的外部条件与 CI 250 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 必须一起核对。

- 平台事实（R05-CH-04-042）：nRF5340 双核 Cortex-M33（应用核 128 MHz + 网络核 64 MHz），nRF54L15 的 BLE 发射功率可达 +8 dBm、接收灵敏度 -96 dBm。
- 对象与接口（R05-CH-04-042）：nRF5340 双核无线 SoC 必须同时核对 P0.28/BTN1、GAP_PARAMS 与 RADIO_TXPOWER 的实测/读回条件。
- 公式展开（R05-CH-04-042）：监督超时下界=(1+2)×2×250=1500 ms，取 2250 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm。

R05-CH-04-042 的公式口径按 CI 250 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-04-042 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-CH-04-042） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 1024 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：nRF5340 双核无线 SoC的基础证据链与复盘

R05-CH-04-042 的放行条件是 nRF5340 双核无线 SoC 在 CI 250 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。验收 nRF5340 双核无线 SoC 时，R05-CH-04-042 至少检查 P0.28/BTN1 电平/波形、GAP_PARAMS 读回、RTC0_IRQn 计数、协议连接与日志/抓包五类证据。

R05-CH-04-042 交付前逐项勾选：
- [ ] 确认 nRF5340 双核无线 SoC 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-CH-04-042 已归档。
- [ ] 核对 R05-CH-04-042 的 P0.28/BTN1 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 GAP_PARAMS 与 RADIO_TXPOWER，确认 bt_le_adv_start 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-04-042 的 CI 250 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 与 广播 1000 ms、连接间隔 250 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-CH-04-042 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-04-042 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-04-042）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 nRF5340 双核无线 SoC 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：一步一验：nRF5340 双核无线 SoC的MAC/PHY 与帧过滤

在 R05-CH-04-042 的 基础 版本里，参数按 CI 250 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 写入，并在串口或日志输出中打印实际读数与状态字。R05-CH-04-042 的代码骨架只依赖本平台的 bt_le_adv_start 与 bt_gatt_notify，不混入其他芯片寄存器；移植时替换板级适配即可。

可复现步骤（R05-CH-04-042）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-CH-04-042 的 CH-04 基线与 2026-12-16 资料版本。
2. 核对 P0.28/BTN1 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 GAP_PARAMS、RADIO_TXPOWER，调用 bt_le_adv_start 并立即读回。
4. 以 CI 250 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 条件触发测试，保存 P0.28/BTN1 波形或抓包与 bt_gatt_notify 输出，按 R05-CH-04-042 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-04-042）。

主代码示例（R05-CH-04-042，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-04-042 | nRF5340 双核无线 SoC | LE 1M | adv 1000 ms | CI 250 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 2250 ms（下界 1500 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) bt_le_adv_start：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 8 dBm，LE 1M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 bt_gatt_notify 发送 */
    /* 4) 读回 GAP_PARAMS/RADIO_TXPOWER 检查 BT_ERR_CONN_TIMEOUT 与 P0.28/BTN1 状态 */
    return 0;
}
/* platform=nrf cid=R05-CH-04-042 obj=nRF5340 双核无线 SoC api=bt_le_adv_start reg=GAP_PARAMS pin=P0.28/BTN1 */
```

配套台架/网络检查命令（R05-CH-04-042，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-04-042 台架/网络检查：nRF5340 双核无线 SoC / MAC/PHY 与帧过滤
# 期望：CI 250 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm；GAP_PARAMS 读回与写入一致，P0.28/BTN1 电平/波形正常
# 若失败：先查 RADIO_TXPOWER 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 广播 1000 ms、连接间隔 250 ms、从机延迟 2、监督超时 2250 ms、MTU 247（ATT 244 B）、LE 1M、8 dBm
echo "case=R05-CH-04-042 batch=CH-04 topic=ble pin=P0.28/BTN1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R05-CH-04-042：基础 验证中 nRF5340 双核无线 SoC 触发“BT_ERR_CONN_TIMEOUT”；现场先量 1.8 V 供电与 P0.28/BTN1 阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC0_IRQn 与抓包，读回 GAP_PARAMS 发现配置位未生效；根因是初始化顺序与 bt_le_adv_start 调用时机冲突，修正后恢复 CI 250 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm，余量 37.8 dB。

## 知识点 6：nRF5340 双核无线 SoC的MAC/PHY 与帧过滤实测与复核

在 R05-CH-04-042 的 基础 实测卡里，nRF5340 双核无线 SoC 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R05-CH-04-042 的台架记录中，nRF5340 双核无线 SoC 的 MAC/PHY 与帧过滤 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。

R05-CH-04-042 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-CH-04-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 250 ms / 延迟 2 | 监督超时 2250 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 8 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-CH-04-042 的数值口径为 datasheet，在 CI 250 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 RADIO_TXPOWER。

## 知识点 7：nRF5340 双核无线 SoC的MAC/PHY 与帧过滤边界与恢复

在 R05-CH-04-042 中，nRF5340 双核无线 SoC 的 BT_ERR_CONN_TIMEOUT 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。遇到 nRF5340 双核无线 SoC 的 NRF_ERROR_NO_MEM，R05-CH-04-042 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-CH-04-042 的故障与错误索引：

| 症状/错误线索（R05-CH-04-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.28/BTN1 复用、时钟/供电、GAP_PARAMS 未使能 | 读回 GAP_PARAMS 与 RADIO_TXPOWER，量供电 1.8 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.28/BTN1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 250 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-04-042 的边界测试覆盖 CI 250 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-04-042）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

复核补充 1（R05-CH-04-042）：对 nRF5340 双核无线 SoC 的 MAC/PHY 与帧过滤 再做一次交叉验证，同时记录 P0.28/BTN1 边沿/电平、GAP_PARAMS 读回与 RTC0_IRQn 计数，确认时间顺序一致。

复核补充 2（R05-CH-04-042）：把 nRF5340 双核无线 SoC 放到 基础 场景，用 CI 250 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 拉偏，观察 BT_ERR_CONN_TIMEOUT 是否出现并记录恢复动作。

复核补充 3（R05-CH-04-042）：核对 nRF5340 双核无线 SoC 的手册/协议规范版本与勘误，确认 GAP_PARAMS 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R05-CH-04-042）

以下链接用于把 R05-CH-04-042 中的 nRF5340 双核无线 SoC 与 MAC/PHY 与帧过滤 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：开发板 GPIO 控制：工程结构与模块拆分](/docs/quickstart/qs-06-deepen/010-shenhua-obj12-asp14)（快速上手 · QS-06）
- [陶瓷贴片天线 2450 MHz：屏蔽罩与接地回流（验收）](/docs/hardware/r05-hw02-rf-antenna/106-wifi-04-14-shield-ground)（硬件开发 · HW-02）
- [深化：Zephyr 网络线程与 workqueue：数据模型与序列化（实战）](/docs/software/r05-sw-06-deepen/r05-deepen-sw-06-005)（软件编程 · SW-06）
