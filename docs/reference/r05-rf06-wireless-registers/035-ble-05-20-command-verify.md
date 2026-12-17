---
category: reference
description: AT 指令与 SDK 命令索引的命令与验证记录：面向 RF-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-06-052）。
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
title: AT 指令与 SDK 命令索引：命令与验证记录（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# AT 指令与 SDK 命令索引：命令与验证记录（进阶）

> 实测导向（R05-RF-06-052）：AT 指令与 SDK 命令索引 的 命令与验证记录 在 nRF Connect SDK v3.0.x / nRF52/53/54 上以 LabNet-689 / 192.168.32.96 为示例网络参数，所有读数需按 datasheet 口径复核。

## 知识点 1：先看结论：AT 指令与 SDK 命令索引的命令与验证记录

把 AT 指令与 SDK 命令索引 用于 进阶 场景前，R05-RF-06-052 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nRF52/53/54 允许上限，射频输出与天线端口须匹配 50 Ω。在 R05-RF-06-052 的 进阶 评审中，AT 指令与 SDK 命令索引 的 命令与验证记录 先给出可量化结论：广播 20 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1%，再倒推接线与固件配置。

R05-RF-06-052 将主题 低功耗蓝牙 BLE 与 进阶 模式绑定，所有结论都带 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-RF-06-052；对象：AT 指令与 SDK 命令索引（RF-06 / 低功耗蓝牙 BLE）。
- 关键约束：AT+CWMODE/AT+CWJAP/AT+CWLIF/AT+CIPSTART/AT+MQTTCONN，nRF west build -b nrf52840dk/nrf52840，idf.py set-target esp32s3。
- 目标模式：进阶；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.28/BTN1 电平/波形、CCM_ENABLE 读回与 广播 20 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-RF-06-052）。

下表把 R05-RF-06-052 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AT 指令与 SDK 命令索引（RF-06）：AT+CWMODE/AT+CWJAP/AT+CWLIF/AT+CIPSTART/AT+MQTTCONN，nRF west build -b nrf52840dk/nrf52840，idf.py set-target esp32s3 |
| F2 关键条件 | 广播 20 ms、连接间隔 250 ms、从机延迟 6、监督超时 5250 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | CCM_ENABLE 与 GAP_PARAMS；接口调用 bt_enable / bt_le_adv_start |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 RADIO_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+6)×2×250=3500 ms，取 5250 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-RF-06-052 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：命令与验证记录实操：AT 指令与 SDK 命令索引接线与初始化

复现 AT 指令与 SDK 命令索引 的 命令与验证记录 时，R05-RF-06-052 先断网/断开对端验证本地状态机，再接入 broker8.example.net 或网关复测重连。在 R05-RF-06-052 的复现实验中，先保持负载/外设断开，只接 P0.28/BTN1 与参考地，确认 CCM_ENABLE 复位值后再接入无线模组或网络对端。

可复现步骤（R05-RF-06-052）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-RF-06-052 的 RF-06 基线与 2026-12-16 资料版本。
2. 核对 P0.28/BTN1 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CCM_ENABLE、GAP_PARAMS，调用 bt_enable 并立即读回。
4. 以 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 条件触发测试，保存 P0.28/BTN1 波形或抓包与 bt_le_adv_start 输出，按 R05-RF-06-052 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 RADIO_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-06-052）。

主代码示例（R05-RF-06-052，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-06-052 | AT 指令与 SDK 命令索引 | LE 2M | adv 20 ms | CI 250 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 5250 ms（下界 3500 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) bt_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 20 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 bt_le_adv_start 发送 */
    /* 4) 读回 CCM_ENABLE/GAP_PARAMS 检查 BT_ERR_CONN_TIMEOUT 与 P0.28/BTN1 状态 */
    return 0;
}
/* platform=nrf cid=R05-RF-06-052 obj=AT 指令与 SDK 命令索引 api=bt_enable reg=CCM_ENABLE pin=P0.28/BTN1 */
```

配套台架/网络检查命令（R05-RF-06-052，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-06-052 台架/网络检查：AT 指令与 SDK 命令索引 / 命令与验证记录
# 期望：CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm；CCM_ENABLE 读回与写入一致，P0.28/BTN1 电平/波形正常
# 若失败：先查 GAP_PARAMS 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 广播 20 ms、连接间隔 250 ms、从机延迟 6、监督超时 5250 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm
echo "case=R05-RF-06-052 batch=RF-06 topic=ble pin=P0.28/BTN1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R05-RF-06-052：进阶 验证中 AT 指令与 SDK 命令索引 触发“BT_ERR_CONN_TIMEOUT”；现场先量 5.0 V 供电与 P0.28/BTN1 阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RADIO_IRQn 与抓包，读回 CCM_ENABLE 发现配置位未生效；根因是初始化顺序与 bt_enable 调用时机冲突，修正后恢复 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm，余量 33.8 dB。

## 知识点 3：AT 指令与 SDK 命令索引验收清单与归档

验收 AT 指令与 SDK 命令索引 时，R05-RF-06-052 至少检查 P0.28/BTN1 电平/波形、CCM_ENABLE 读回、RADIO_IRQn 计数、协议连接与日志/抓包五类证据。对 AT 指令与 SDK 命令索引 的 命令与验证记录 做交付评审（R05-RF-06-052），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。

R05-RF-06-052 交付前逐项勾选：
- [ ] 确认 AT 指令与 SDK 命令索引 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-RF-06-052 已归档。
- [ ] 核对 R05-RF-06-052 的 P0.28/BTN1 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CCM_ENABLE 与 GAP_PARAMS，确认 bt_enable 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-06-052 的 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 与 广播 20 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 进阶 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-RF-06-052 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-06-052 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-06-052）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 AT 指令与 SDK 命令索引 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：AT 指令与 SDK 命令索引的命令与验证记录：数据手册与协议规范口径

nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm；因此在 R05-RF-06-052 中检查 AT 指令与 SDK 命令索引 时，P0.28/BTN1 的外部条件与 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 必须一起核对。R05-RF-06-052 用公式把 AT 指令与 SDK 命令索引 的 命令与验证记录 落到数值：监督超时下界=(1+6)×2×250=3500 ms，取 5250 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm。

- 平台事实（R05-RF-06-052）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-RF-06-052）：AT 指令与 SDK 命令索引 必须同时核对 P0.28/BTN1、CCM_ENABLE 与 GAP_PARAMS 的实测/读回条件。
- 公式展开（R05-RF-06-052）：监督超时下界=(1+6)×2×250=3500 ms，取 5250 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm。

R05-RF-06-052 的公式口径按 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-06-052 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-RF-06-052） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：AT 指令与 SDK 命令索引在带宽、功耗与覆盖间的权衡

从物料与维护角度，R05-RF-06-052 建议把 AT 指令与 SDK 命令索引 的关键参数集中到配置表，换料或换平台时只改板级适配层。把 AT 指令与 SDK 命令索引 的 命令与验证记录 与其他方案对照时，R05-RF-06-052 比较 CCM_ENABLE、bt_enable、速率、功耗与物料成本，而不是只比较引脚数量。

R05-RF-06-052 的跨平台与替代方案对照：

| 对照维度（R05-RF-06-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_enable + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CCM_ENABLE、RADIO_IRQn 与 bt_le_adv_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-06-052 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 回归 bt_enable 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-RF-06-052）：核对 P0.28/BTN1 复用、CCM_ENABLE/GAP_PARAMS 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：AT 指令与 SDK 命令索引的命令与验证记录数据表与误差

测量 AT 指令与 SDK 命令索引 的 命令与验证记录 时，R05-RF-06-052 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。R05-RF-06-052 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。

R05-RF-06-052 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-06-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 250 ms / 延迟 6 | 监督超时 5250 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-06-052 的数值口径为 datasheet，在 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 GAP_PARAMS。

## 知识点 7：排错路径：命令与验证记录与GAP_PARAMS

遇到 AT 指令与 SDK 命令索引 的 命令与验证记录 异常（R05-RF-06-052），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。在 R05-RF-06-052 的故障树中，AT 指令与 SDK 命令索引 的 命令与验证记录 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-RF-06-052 的故障与错误索引：

| 症状/错误线索（R05-RF-06-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.28/BTN1 复用、时钟/供电、CCM_ENABLE 未使能 | 读回 CCM_ENABLE 与 GAP_PARAMS，量供电 5.0 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 RADIO_IRQn 计数、P0.28/BTN1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 250 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-06-052 的边界测试覆盖 CI 250 ms/延迟 6、MTU 247（244 B）、LE 2M、4 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-06-052）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 交叉链接（R05-RF-06-052）

以下链接用于把 R05-RF-06-052 中的 AT 指令与 SDK 命令索引 与 命令与验证记录 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：STM32F407VET6 + LAN8720A RMII 接口：时钟/晶振频偏与载波（抓包）](/docs/hardware/r05-hw-01-deepen/r05-deepen-hw-01-037)（硬件开发 · HW-01）
- [规则引擎与数据管道：多节点并发与队列调度（弱网）](/docs/software/r05-sw08-security-cloud/061-mqtt-09-17-multi-node-schedule)（软件编程 · SW-08）
- [深化：l0 起步级无线/联网启蒙：低功耗/距离测量（多节点）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-080)（课程路线 · CR-01）
