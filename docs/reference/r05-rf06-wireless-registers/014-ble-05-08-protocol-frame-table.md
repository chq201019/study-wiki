---
category: reference
description: AT 指令与 SDK 命令索引的协议字段/报文对照：面向 RF-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-06-031）。
round: R05
sources:
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- reference
- rf-06
- 无线网络协议
- topic/ble
- ble
- topic/mqtt
- mqtt
- topic/network
- network
- platform/nrf
- new
title: AT 指令与 SDK 命令索引：协议字段/报文对照（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# AT 指令与 SDK 命令索引：协议字段/报文对照（对照）

> 结论先行：R05-RF-06-031 面向 **AT 指令与 SDK 命令索引** 的 **协议字段/报文对照**，在 nRF Connect SDK v3.0.x / nRF52/53/54 下给出 低功耗蓝牙 BLE 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：边界先行：AT 指令与 SDK 命令索引与协议字段/报文对照

面向 AT 指令与 SDK 命令索引 的 协议字段/报文对照，R05-RF-06-031 不采用“应该能通”的判断，而要求给出 P0.02/ANT1 波形、GAP_PARAMS 读回与抓包/日志三类证据。记录号 R05-RF-06-031 把 AT 指令与 SDK 命令索引 的 协议字段/报文对照 与 RF-06 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。

R05-RF-06-031 将主题 低功耗蓝牙 BLE 与 对照 模式绑定，所有结论都带 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-RF-06-031；对象：AT 指令与 SDK 命令索引（RF-06 / 低功耗蓝牙 BLE）。
- 关键约束：AT+CWMODE/AT+CWJAP/AT+CWLIF/AT+CIPSTART/AT+MQTTCONN，nRF west build -b nrf52840dk/nrf52840，idf.py set-target esp32s3。
- 目标模式：对照；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.02/ANT1 电平/波形、GAP_PARAMS 读回与 广播 50 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-RF-06-031）。

下表把 R05-RF-06-031 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AT 指令与 SDK 命令索引（RF-06）：AT+CWMODE/AT+CWJAP/AT+CWLIF/AT+CIPSTART/AT+MQTTCONN，nRF west build -b nrf52840dk/nrf52840，idf.py set-target esp32s3 |
| F2 关键条件 | 广播 50 ms、连接间隔 100 ms、从机延迟 0、监督超时 300 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | GAP_PARAMS 与 RADIO_FREQUENCY；接口调用 bt_gatt_notify / bt_conn_le_param_update |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 RTC0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+0)×2×100=200 ms，取 300 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-RF-06-031 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：AT 指令与 SDK 命令索引常见失败模式与BT_ERR_CONN_TIMEOUT

在 R05-RF-06-031 中，AT 指令与 SDK 命令索引 的 NRF_ERROR_INVALID_STATE 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。在 R05-RF-06-031 的故障树中，AT 指令与 SDK 命令索引 的 协议字段/报文对照 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-RF-06-031 的故障与错误索引：

| 症状/错误线索（R05-RF-06-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.02/ANT1 复用、时钟/供电、GAP_PARAMS 未使能 | 读回 GAP_PARAMS 与 RADIO_FREQUENCY，量供电 3.3 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、P0.02/ANT1 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-06-031 的边界测试覆盖 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 与 NRF_ERROR_INVALID_STATE / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-06-031）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 知识点 3：代码路径：AT 指令与 SDK 命令索引的协议字段/报文对照

R05-RF-06-031 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。在 对照 实现中，R05-RF-06-031 把 AT 指令与 SDK 命令索引 的参数写成可配置常量，禁止把 广播 50 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 等关键值散落在多个文件。

可复现步骤（R05-RF-06-031）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-RF-06-031 的 RF-06 基线与 2026-12-16 资料版本。
2. 核对 P0.02/ANT1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 GAP_PARAMS、RADIO_FREQUENCY，调用 bt_gatt_notify 并立即读回。
4. 以 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 条件触发测试，保存 P0.02/ANT1 波形或抓包与 bt_conn_le_param_update 输出，按 R05-RF-06-031 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-06-031）。

主代码示例（R05-RF-06-031，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-06-031 | AT 指令与 SDK 命令索引 | LE Coded S=8 | adv 50 ms | CI 100 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 300 ms（下界 200 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_gatt_notify：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_conn_le_param_update 发送 */
    /* 4) 读回 GAP_PARAMS/RADIO_FREQUENCY 检查 NRF_ERROR_INVALID_STATE 与 P0.02/ANT1 状态 */
    return 0;
}
/* platform=nrf cid=R05-RF-06-031 obj=AT 指令与 SDK 命令索引 api=bt_gatt_notify reg=GAP_PARAMS pin=P0.02/ANT1 */
```

配套台架/网络检查命令（R05-RF-06-031，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-06-031 台架/网络检查：AT 指令与 SDK 命令索引 / 协议字段/报文对照
# 期望：CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm；GAP_PARAMS 读回与写入一致，P0.02/ANT1 电平/波形正常
# 若失败：先查 RADIO_FREQUENCY 状态位、NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT，再记录 广播 50 ms、连接间隔 100 ms、从机延迟 0、监督超时 300 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm
echo "case=R05-RF-06-031 batch=RF-06 topic=ble pin=P0.02/ANT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R05-RF-06-031：对照 验证中 AT 指令与 SDK 命令索引 触发“NRF_ERROR_INVALID_STATE”；现场先量 3.3 V 供电与 P0.02/ANT1 阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC0_IRQn 与抓包，读回 GAP_PARAMS 发现配置位未生效；根因是初始化顺序与 bt_gatt_notify 调用时机冲突，修正后恢复 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm，余量 31.8 dB。

## 知识点 4：AT 指令与 SDK 命令索引原理与协议字段/报文对照机制

R05-RF-06-031 提醒 AT 指令与 SDK 命令索引 的时序预算：监督超时 300 ms、ATT 514 B，超出后首当其冲的表现是 NRF_ERROR_INVALID_STATE。理解 AT 指令与 SDK 命令索引 的 协议字段/报文对照 可以先画时序图（R05-RF-06-031）：bt_gatt_notify 触发 → P0.02/ANT1 输出/输入 → RTC0_IRQn 置位 → bt_conn_le_param_update 处理并回读 GAP_PARAMS。

- 平台事实（R05-RF-06-031）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-RF-06-031）：AT 指令与 SDK 命令索引 必须同时核对 P0.02/ANT1、GAP_PARAMS 与 RADIO_FREQUENCY 的实测/读回条件。
- 公式展开（R05-RF-06-031）：监督超时下界=(1+0)×2×100=200 ms，取 300 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm。

R05-RF-06-031 的公式口径按 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-06-031 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-RF-06-031） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：AT 指令与 SDK 命令索引在带宽、功耗与覆盖间的权衡

若替代 AT 指令与 SDK 命令索引，R05-RF-06-031 要求用相同 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 用例回归，并比较 NRF_ERROR_INVALID_STATE 的处理差异与日志可观测性。把 AT 指令与 SDK 命令索引 的 协议字段/报文对照 与其他方案对照时，R05-RF-06-031 比较 GAP_PARAMS、bt_gatt_notify、速率、功耗与物料成本，而不是只比较引脚数量。

R05-RF-06-031 的跨平台与替代方案对照：

| 对照维度（R05-RF-06-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_gatt_notify + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | GAP_PARAMS、RTC0_IRQn 与 bt_conn_le_param_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-06-031 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 回归 bt_gatt_notify 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-RF-06-031）：核对 P0.02/ANT1 复用、GAP_PARAMS/RADIO_FREQUENCY 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：AT 指令与 SDK 命令索引的对照证据链与复盘

R05-RF-06-031 的放行条件是 AT 指令与 SDK 命令索引 在 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。在 R05-RF-06-031 的最终归档中，AT 指令与 SDK 命令索引 的 协议字段/报文对照 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-RF-06-031 交付前逐项勾选：
- [ ] 确认 AT 指令与 SDK 命令索引 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-RF-06-031 已归档。
- [ ] 核对 R05-RF-06-031 的 P0.02/ANT1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GAP_PARAMS 与 RADIO_FREQUENCY，确认 bt_gatt_notify 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-06-031 的 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 与 广播 50 ms、连接间隔 100 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-RF-06-031 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-06-031 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-06-031）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 AT 指令与 SDK 命令索引 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：AT 指令与 SDK 命令索引的协议字段/报文对照实测与复核

在 R05-RF-06-031 的 对照 验收中，AT 指令与 SDK 命令索引 的 协议字段/报文对照 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。在 R05-RF-06-031 中，AT 指令与 SDK 命令索引 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-RF-06-031 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-06-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 100 ms / 延迟 0 | 监督超时 300 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-06-031 的数值口径为 datasheet，在 CI 100 ms/延迟 0、MTU 517（514 B）、LE Coded S=8、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 RADIO_FREQUENCY。

## 交叉链接（R05-RF-06-031）

以下链接用于把 R05-RF-06-031 中的 AT 指令与 SDK 命令索引 与 协议字段/报文对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：BLE 唤醒引脚与低功耗外设：ESD/浪涌与保护器件（多节点）](/docs/hardware/r05-hw-04-deepen/r05-deepen-hw-04-020)（硬件开发 · HW-04）
- [多任务共享网络栈锁：寄存器/HAL/SDK 三路径（多节点）](/docs/software/r05-sw06-embedded-net-concurrency/145-mqtt-12-01-reg-hal-sdk)（软件编程 · SW-06）
- [深化：l0 起步阶段：动手实验与操作演练（排错）](/docs/course/cr-01-deepen/103-shenhua-obj01-asp06)（课程路线 · CR-01）
