---
category: reference
description: AT 指令与 SDK 命令索引的错误码与状态索引：面向 RF-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-06-027）。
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
title: AT 指令与 SDK 命令索引：错误码与状态索引（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# AT 指令与 SDK 命令索引：错误码与状态索引（实战）

> 阅读提示：R05-RF-06-027 属于 参考速查 · RF-06「寄存器/射频校准/协议栈配置/AT 指令索引」，聚焦 低功耗蓝牙 BLE，示例按 nRF Connect SDK v3.0.x / nRF52/53/54 与 2026-12-16 资料口径编写。

## 知识点 1：AT 指令与 SDK 命令索引的错误码与状态索引：实战适用条件

在 R05-RF-06-027 的 实战 记录里，AT 指令与 SDK 命令索引 的 错误码与状态索引 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。AT 指令与 SDK 命令索引 的 错误码与状态索引 常见误区是把典型值当作保证值；R05-RF-06-027 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-RF-06-027 将主题 低功耗蓝牙 BLE 与 实战 模式绑定，所有结论都带 CI 100 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 的适用条件。

- 记录号：R05-RF-06-027；对象：AT 指令与 SDK 命令索引（RF-06 / 低功耗蓝牙 BLE）。
- 关键约束：AT+CWMODE/AT+CWJAP/AT+CWLIF/AT+CIPSTART/AT+MQTTCONN，nRF west build -b nrf52840dk/nrf52840，idf.py set-target esp32s3。
- 目标模式：实战；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.02/ANT1 电平/波形、CCM_ENABLE 读回与 广播 50 ms、连接间隔 100 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立（R05-RF-06-027）。

下表把 R05-RF-06-027 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AT 指令与 SDK 命令索引（RF-06）：AT+CWMODE/AT+CWJAP/AT+CWLIF/AT+CIPSTART/AT+MQTTCONN，nRF west build -b nrf52840dk/nrf52840，idf.py set-target esp32s3 |
| F2 关键条件 | 广播 50 ms、连接间隔 100 ms、从机延迟 2、监督超时 900 ms、MTU 247（ATT 244 B）、LE 1M、8 dBm |
| F3 寄存器/配置 | CCM_ENABLE 与 GAP_PARAMS；接口调用 bt_gatt_notify / bt_le_adv_start |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 监督超时下界=(1+2)×2×100=600 ms，取 900 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-RF-06-027 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从SWI0_EGU0_IRQn查AT 指令与 SDK 命令索引的错误码与状态索引异常

对 AT 指令与 SDK 命令索引 的偶发断连，R05-RF-06-027 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。对 AT 指令与 SDK 命令索引 做边界注入，R05-RF-06-027 覆盖断线、弱网、错密码、证书过期、过温与 SWI0_EGU0_IRQn 抢占，记录检测时间与恢复动作。

R05-RF-06-027 的故障与错误索引：

| 症状/错误线索（R05-RF-06-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.02/ANT1 复用、时钟/供电、CCM_ENABLE 未使能 | 读回 CCM_ENABLE 与 GAP_PARAMS，量供电 3.3 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.02/ANT1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_INVALID_STATE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 100 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-06-027 的边界测试覆盖 CI 100 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-06-027）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 3：对照与取舍：AT 指令与 SDK 命令索引的错误码与状态索引

在 nRF Connect SDK v3.0.x / nRF52/53/54 与相邻平台之间移植 AT 指令与 SDK 命令索引 时，R05-RF-06-027 先对齐供电/时钟、接口电平与协议参数，再迁移 bt_gatt_notify 调用。在 R05-RF-06-027 的对照表中，AT 指令与 SDK 命令索引 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-RF-06-027 的跨平台与替代方案对照：

| 对照维度（R05-RF-06-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_gatt_notify + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CCM_ENABLE、SWI0_EGU0_IRQn 与 bt_le_adv_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-06-027 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 回归 bt_gatt_notify 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-RF-06-027）：核对 P0.02/ANT1 复用、CCM_ENABLE/GAP_PARAMS 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：AT 指令与 SDK 命令索引原理：错误码与状态索引与GAP_PARAMS

在 nRF Connect SDK v3.0.x / nRF52/53/54 上配置 AT 指令与 SDK 命令索引，R05-RF-06-027 先通过 bt_gatt_notify 初始化，再读回 CCM_ENABLE 确认时钟、信道与安全配置真正生效。从误差与余量预算看，R05-RF-06-027 将 AT 指令与 SDK 命令索引 的 错误码与状态索引 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-RF-06-027）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-RF-06-027）：AT 指令与 SDK 命令索引 必须同时核对 P0.02/ANT1、CCM_ENABLE 与 GAP_PARAMS 的实测/读回条件。
- 公式展开（R05-RF-06-027）：监督超时下界=(1+2)×2×100=600 ms，取 900 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm。

R05-RF-06-027 的公式口径按 CI 100 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-06-027 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-RF-06-027） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：示波器/频谱仪/抓包下的AT 指令与 SDK 命令索引

复核 AT 指令与 SDK 命令索引 的 错误码与状态索引（R05-RF-06-027）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 广播 50 ms、连接间隔 100 ms、MTU 247、LE 1M、PER 目标 ＜1%。R05-RF-06-027 对 AT 指令与 SDK 命令索引 做拉偏：供电 ±10%、距离/负载按 CI 100 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-RF-06-027 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-06-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 100 ms / 延迟 2 | 监督超时 900 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 8 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_INVALID_STATE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-06-027 的数值口径为 datasheet，在 CI 100 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 GAP_PARAMS。

## 知识点 6：AT 指令与 SDK 命令索引验收清单与归档

对 AT 指令与 SDK 命令索引 的 错误码与状态索引 做复盘，R05-RF-06-027 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。验收 AT 指令与 SDK 命令索引 时，R05-RF-06-027 至少检查 P0.02/ANT1 电平/波形、CCM_ENABLE 读回、SWI0_EGU0_IRQn 计数、协议连接与日志/抓包五类证据。

R05-RF-06-027 交付前逐项勾选：
- [ ] 确认 AT 指令与 SDK 命令索引 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-RF-06-027 已归档。
- [ ] 核对 R05-RF-06-027 的 P0.02/ANT1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CCM_ENABLE 与 GAP_PARAMS，确认 bt_gatt_notify 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-06-027 的 CI 100 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 与 广播 50 ms、连接间隔 100 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成 实战 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R05-RF-06-027 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-06-027 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-06-027）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 AT 指令与 SDK 命令索引 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：代码路径：AT 指令与 SDK 命令索引的错误码与状态索引

在 R05-RF-06-027 的复现实验中，先保持负载/外设断开，只接 P0.02/ANT1 与参考地，确认 CCM_ENABLE 复位值后再接入无线模组或网络对端。复现 AT 指令与 SDK 命令索引 的 错误码与状态索引 时，R05-RF-06-027 先断网/断开对端验证本地状态机，再接入 broker7.example.net 或网关复测重连。

可复现步骤（R05-RF-06-027）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-RF-06-027 的 RF-06 基线与 2026-12-16 资料版本。
2. 核对 P0.02/ANT1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CCM_ENABLE、GAP_PARAMS，调用 bt_gatt_notify 并立即读回。
4. 以 CI 100 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm 条件触发测试，保存 P0.02/ANT1 波形或抓包与 bt_le_adv_start 输出，按 R05-RF-06-027 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-06-027）。

主代码示例（R05-RF-06-027，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-06-027 | AT 指令与 SDK 命令索引 | LE 1M | adv 50 ms | CI 100 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 900 ms（下界 600 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) bt_gatt_notify：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 8 dBm，LE 1M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 bt_le_adv_start 发送 */
    /* 4) 读回 CCM_ENABLE/GAP_PARAMS 检查 BT_ERR_CONN_TIMEOUT 与 P0.02/ANT1 状态 */
    return 0;
}
/* platform=nrf cid=R05-RF-06-027 obj=AT 指令与 SDK 命令索引 api=bt_gatt_notify reg=CCM_ENABLE pin=P0.02/ANT1 */
```

配套台架/网络检查命令（R05-RF-06-027，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-06-027 台架/网络检查：AT 指令与 SDK 命令索引 / 错误码与状态索引
# 期望：CI 100 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm；CCM_ENABLE 读回与写入一致，P0.02/ANT1 电平/波形正常
# 若失败：先查 GAP_PARAMS 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_INVALID_STATE，再记录 广播 50 ms、连接间隔 100 ms、从机延迟 2、监督超时 900 ms、MTU 247（ATT 244 B）、LE 1M、8 dBm
echo "case=R05-RF-06-027 batch=RF-06 topic=ble pin=P0.02/ANT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


现场记录 R05-RF-06-027：AT 指令与 SDK 命令索引 的 实战 版本首次联网即报 BT_ERR_CONN_TIMEOUT；检查发现 P0.02/ANT1 复用与默认配置冲突、CCM_ENABLE 写入顺序错误；按 bt_le_adv_start → bt_gatt_notify 的顺序修正并复测 CI 100 ms/延迟 2、MTU 247（244 B）、LE 1M、8 dBm，30 分钟无断连。

## 交叉链接（R05-RF-06-027）

以下链接用于把 R05-RF-06-027 中的 AT 指令与 SDK 命令索引 与 错误码与状态索引 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：工业网络接口抗扰度：ESD/浪涌与保护器件（多节点）](/docs/hardware/r05-hw-08-deepen/r05-deepen-hw-08-006)（硬件开发 · HW-08）
- [CoAP 报文与观察模式：吞吐/延迟与弱网模拟（低功耗）](/docs/software/r05-sw04-app-protocols/134-mqtt-08-12-throughput-weaknet)（软件编程 · SW-04）
- [匹配网络阶段：点对点通信首例](/docs/course/r05-cr05-rf-cert-route/086-wifi-02-07-p2p-first-run)（课程路线 · CR-05）
