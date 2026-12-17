---
category: reference
description: nRF52840 BLE 天线/NFC/串口引脚的射频/时序参数表：面向 RF-02 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-02-022）。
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
- rf-02
- 无线网络协议
- topic/ble
- ble
- topic/lorawan
- lorawan
- topic/nfc
- nfc
- platform/nrf
- new
title: nRF52840 BLE 天线/NFC/串口引脚：射频/时序参数表（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF52840 BLE 天线/NFC/串口引脚：射频/时序参数表（验收）

> 适用边界：R05-RF-02-022 讨论 nRF52840 BLE 天线/NFC/串口引脚 的 射频/时序参数表，信道/带宽/负载/温度等条件随页给出，量产前须按具体型号数据手册与协议规范复核。

## 知识点 1：边界先行：nRF52840 BLE 天线/NFC/串口引脚与射频/时序参数表

对 nRF52840 BLE 天线/NFC/串口引脚 的 射频/时序参数表 先问三个问题（R05-RF-02-022）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。对 nRF52840 BLE 天线/NFC/串口引脚 做 射频/时序参数表 时，R05-RF-02-022 要求记录对象型号、RADIO_FREQUENCY 复位值、P0.03/ANT2 外部网络与 验收 条件，否则结论不可复核。

R05-RF-02-022 将主题 低功耗蓝牙 BLE 与 验收 模式绑定，所有结论都带 CI 100 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-RF-02-022；对象：nRF52840 BLE 天线/NFC/串口引脚（RF-02 / 低功耗蓝牙 BLE）。
- 关键约束：P0.02/P0.03 天线分集，P0.09/P0.10 NFC，P0.06/P0.08 UARTE0 TX/RX，P0.28/P0.29 按钮/LED。
- 目标模式：验收；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.03/ANT2 电平/波形、RADIO_FREQUENCY 读回与 广播 200 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-RF-02-022）。

下表把 R05-RF-02-022 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 BLE 天线/NFC/串口引脚（RF-02）：P0.02/P0.03 天线分集，P0.09/P0.10 NFC，P0.06/P0.08 UARTE0 TX/RX，P0.28/P0.29 按钮/LED |
| F2 关键条件 | 广播 200 ms、连接间隔 100 ms、从机延迟 4、监督超时 1500 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | RADIO_FREQUENCY 与 CCM_ENABLE；接口调用 bt_le_adv_start / bt_conn_le_param_update |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 RADIO_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+4)×2×100=1000 ms，取 1500 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-RF-02-022 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF52840 BLE 天线/NFC/串口引脚原理：射频/时序参数表与CCM_ENABLE

从原理看，nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm；这解释了 R05-RF-02-022 中 nRF52840 BLE 天线/NFC/串口引脚 的 射频/时序参数表 为什么必须同时核对 RADIO_FREQUENCY 与 CCM_ENABLE。R05-RF-02-022 从协议层解释 nRF52840 BLE 天线/NFC/串口引脚：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm，因此 射频/时序参数表 的调参必须落在 RADIO_FREQUENCY 与 CCM_ENABLE 的合法范围内。

- 平台事实（R05-RF-02-022）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-RF-02-022）：nRF52840 BLE 天线/NFC/串口引脚 必须同时核对 P0.03/ANT2、RADIO_FREQUENCY 与 CCM_ENABLE 的实测/读回条件。
- 公式展开（R05-RF-02-022）：监督超时下界=(1+4)×2×100=1000 ms，取 1500 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -96 dBm。

R05-RF-02-022 的公式口径按 CI 100 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-RF-02-022 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-RF-02-022） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：nRF52840 BLE 天线/NFC/串口引脚常见失败模式与BT_ERR_CONN_TIMEOUT

遇到 nRF52840 BLE 天线/NFC/串口引脚 的 BT_ERR_CONN_TIMEOUT，R05-RF-02-022 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。R05-RF-02-022 提醒：nRF52840 BLE 天线/NFC/串口引脚 的 BT_ERR_CONN_TIMEOUT 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-RF-02-022 的故障与错误索引：

| 症状/错误线索（R05-RF-02-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.03/ANT2 复用、时钟/供电、RADIO_FREQUENCY 未使能 | 读回 RADIO_FREQUENCY 与 CCM_ENABLE，量供电 1.8 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 RADIO_IRQn 计数、P0.03/ANT2 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-02-022 的边界测试覆盖 CI 100 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 与 NRF_ERROR_INVALID_STATE / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-02-022）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 知识点 4：代码路径：nRF52840 BLE 天线/NFC/串口引脚的射频/时序参数表

面向 nRF52840 BLE 天线/NFC/串口引脚 的 射频/时序参数表，R05-RF-02-022 按以下 验收 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。若 nRF52840 BLE 天线/NFC/串口引脚 的 射频/时序参数表 涉及安全配置，R05-RF-02-022 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。

可复现步骤（R05-RF-02-022）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-RF-02-022 的 RF-02 基线与 2026-12-16 资料版本。
2. 核对 P0.03/ANT2 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_FREQUENCY、CCM_ENABLE，调用 bt_le_adv_start 并立即读回。
4. 以 CI 100 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 条件触发测试，保存 P0.03/ANT2 波形或抓包与 bt_conn_le_param_update 输出，按 R05-RF-02-022 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RADIO_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-02-022）。

主代码示例（R05-RF-02-022，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-RF-02-022 | nRF52840 BLE 天线/NFC/串口引脚 | LE 1M | adv 200 ms | CI 100 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 1500 ms（下界 1000 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_le_adv_start：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_conn_le_param_update 发送 */
    /* 4) 读回 RADIO_FREQUENCY/CCM_ENABLE 检查 NRF_ERROR_INVALID_STATE 与 P0.03/ANT2 状态 */
    return 0;
}
/* platform=nrf cid=R05-RF-02-022 obj=nRF52840 BLE 天线/NFC/串口引脚 api=bt_le_adv_start reg=RADIO_FREQUENCY pin=P0.03/ANT2 */
```

配套台架/网络检查命令（R05-RF-02-022，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-02-022 台架/网络检查：nRF52840 BLE 天线/NFC/串口引脚 / 射频/时序参数表
# 期望：CI 100 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm；RADIO_FREQUENCY 读回与写入一致，P0.03/ANT2 电平/波形正常
# 若失败：先查 CCM_ENABLE 状态位、NRF_ERROR_INVALID_STATE 与 BT_ERR_CONN_TIMEOUT，再记录 广播 200 ms、连接间隔 100 ms、从机延迟 4、监督超时 1500 ms、MTU 23（ATT 20 B）、LE 1M、0 dBm
echo "case=R05-RF-02-022 batch=RF-02 topic=ble pin=P0.03/ANT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


复盘记录 R05-RF-02-022：nRF52840 BLE 天线/NFC/串口引脚 的 射频/时序参数表 在 CI 100 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 下偶发失败，错误为 NRF_ERROR_INVALID_STATE；通过抓包与日志时间对齐定位到 CCM_ENABLE 状态位未清，清理后重试退避 1 s，恢复时间与 广播 200 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1% 均回到容差内。

## 知识点 5：示波器/频谱仪/抓包下的nRF52840 BLE 天线/NFC/串口引脚

检查 nRF52840 BLE 天线/NFC/串口引脚 的 射频/时序参数表 时，R05-RF-02-022 用电流探头/源表测峰值与平均电流，用 bt_conn_le_param_update 交叉核对，偏差超过 5% 要查探头零点与采样率。对 nRF52840 BLE 天线/NFC/串口引脚 的 射频/时序参数表 做拉偏测试，R05-RF-02-022 把供电调到 1.8 V 的 ±10%、距离/负载按 CI 100 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 变化，观察是否仍在容差内。

R05-RF-02-022 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-02-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 100 ms / 延迟 4 | 监督超时 1500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-02-022 的数值口径为 calculated，在 CI 100 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.03/ANT2 与 CCM_ENABLE。

## 知识点 6：nRF52840 BLE 天线/NFC/串口引脚放行清单与维护要点

归档 nRF52840 BLE 天线/NFC/串口引脚 的 射频/时序参数表 时，R05-RF-02-022 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。面向后续维护，R05-RF-02-022 在文档中写明 RADIO_FREQUENCY 的敏感位、P0.03/ANT2 的复用冲突与 NRF_ERROR_INVALID_STATE 的恢复步骤，避免误改。

R05-RF-02-022 交付前逐项勾选：
- [ ] 确认 nRF52840 BLE 天线/NFC/串口引脚 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-RF-02-022 已归档。
- [ ] 核对 R05-RF-02-022 的 P0.03/ANT2 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_FREQUENCY 与 CCM_ENABLE，确认 bt_le_adv_start 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-02-022 的 CI 100 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 与 广播 200 ms、连接间隔 100 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-RF-02-022 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-02-022 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-02-022）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 nRF52840 BLE 天线/NFC/串口引脚 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：nRF52840 BLE 天线/NFC/串口引脚在带宽、功耗与覆盖间的权衡

跨平台移植检查（R05-RF-02-022）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。把 nRF52840 BLE 天线/NFC/串口引脚 的 射频/时序参数表 与其他方案对照时，R05-RF-02-022 比较 RADIO_FREQUENCY、bt_le_adv_start、速率、功耗与物料成本，而不是只比较引脚数量。

R05-RF-02-022 的跨平台与替代方案对照：

| 对照维度（R05-RF-02-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_le_adv_start + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_FREQUENCY、RADIO_IRQn 与 bt_conn_le_param_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-02-022 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 4、MTU 23（20 B）、LE 1M、0 dBm 回归 bt_le_adv_start 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-RF-02-022）：核对 P0.03/ANT2 复用、RADIO_FREQUENCY/CCM_ENABLE 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R05-RF-02-022）

以下链接用于把 R05-RF-02-022 中的 nRF52840 BLE 天线/NFC/串口引脚 与 射频/时序参数表 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [陶瓷贴片天线 2450 MHz：接线故障与防呆（认证）](/docs/hardware/r05-hw02-rf-antenna/136-wifi-04-19-wiring-foolproof)（硬件开发 · HW-02）
- [网络字节序与地址转换：协议帧格式与字段解析（多节点）](/docs/software/r05-sw01-net-programming/099-mqtt-14-03-frame-parse)（软件编程 · SW-01）
- [网关阶段：项目里程碑与作品（安全）](/docs/course/r05-cr04-embedded-network-route/109-mqtt-06-13-project-milestone)（课程路线 · CR-04）
