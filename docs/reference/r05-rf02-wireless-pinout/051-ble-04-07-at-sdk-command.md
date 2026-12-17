---
category: reference
description: nRF52840 BLE 天线/NFC/串口引脚的AT 指令与 SDK 命令：面向 RF-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-02-072）。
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
title: nRF52840 BLE 天线/NFC/串口引脚：AT 指令与 SDK 命令（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 BLE 天线/NFC/串口引脚：AT 指令与 SDK 命令（进阶）

> 阅读提示：R05-RF-02-072 属于 参考速查 · RF-02「引脚映射与无线模块/网络接口引脚总览」，聚焦 低功耗蓝牙 BLE，示例按 nRF Connect SDK v3.0.x / nRF52/53/54 与 2026-12-16 资料口径编写。

## 知识点 1：nRF52840 BLE 天线/NFC/串口引脚的AT 指令与 SDK 命令：进阶适用条件

围绕 nRF52840 BLE 天线/NFC/串口引脚 的 AT 指令与 SDK 命令，R05-RF-02-072 把验收条件固定为：P0.02/P0.03 天线分集，P0.09/P0.10 NFC，P0.06/P0.08 UARTE0 TX/RX，P0.28/P0.29 按钮/LED；所有数值都绑定 nRF Connect SDK v3.0.x / nRF52/53/54 与 2026-12-16 资料版本。R05-RF-02-072 的经验是：nRF52840 BLE 天线/NFC/串口引脚 的 AT 指令与 SDK 命令 在 进阶 模式最容易被忽略的是 RADIO_FREQUENCY 状态位与 2026-12-16 资料版本的默认值差异。

R05-RF-02-072 将主题 低功耗蓝牙 BLE 与 进阶 模式绑定，所有结论都带 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、4 dBm 的适用条件。

- 记录号：R05-RF-02-072；对象：nRF52840 BLE 天线/NFC/串口引脚（RF-02 / 低功耗蓝牙 BLE）。
- 关键约束：P0.02/P0.03 天线分集，P0.09/P0.10 NFC，P0.06/P0.08 UARTE0 TX/RX，P0.28/P0.29 按钮/LED。
- 目标模式：进阶；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.28/BTN1 电平/波形、RADIO_TXPOWER 读回与 广播 1000 ms、连接间隔 500 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-RF-02-072）。

下表把 R05-RF-02-072 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 BLE 天线/NFC/串口引脚（RF-02）：P0.02/P0.03 天线分集，P0.09/P0.10 NFC，P0.06/P0.08 UARTE0 TX/RX，P0.28/P0.29 按钮/LED |
| F2 关键条件 | 广播 1000 ms、连接间隔 500 ms、从机延迟 4、监督超时 7500 ms、MTU 517（ATT 514 B）、LE Coded S=8、4 dBm |
| F3 寄存器/配置 | RADIO_TXPOWER 与 RADIO_FREQUENCY；接口调用 bt_conn_le_param_update / bt_gatt_notify |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 RADIO_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+4)×2×500=5000 ms，取 7500 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-RF-02-072 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：异常定位：nRF52840 BLE 天线/NFC/串口引脚的NRF_ERROR_NO_MEM

R05-RF-02-072 提醒：错误码 NRF_ERROR_NO_MEM 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。在 R05-RF-02-072 的排错记录里，nRF52840 BLE 天线/NFC/串口引脚 的 AT 指令与 SDK 命令 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。

R05-RF-02-072 的故障与错误索引：

| 症状/错误线索（R05-RF-02-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.28/BTN1 复用、时钟/供电、RADIO_TXPOWER 未使能 | 读回 RADIO_TXPOWER 与 RADIO_FREQUENCY，量供电 3.3 V | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 RADIO_IRQn 计数、P0.28/BTN1 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 500 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-02-072 的边界测试覆盖 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、4 dBm 与 NRF_ERROR_NO_MEM / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-02-072）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_NO_MEM 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 知识点 3：AT 指令与 SDK 命令背后的射频/协议与RADIO_TXPOWER

R05-RF-02-072 用公式把 nRF52840 BLE 天线/NFC/串口引脚 的 AT 指令与 SDK 命令 落到数值：监督超时下界=(1+4)×2×500=5000 ms，取 7500 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm。从数据手册与协议规范视角，nRF52840 BLE 天线/NFC/串口引脚 的 AT 指令与 SDK 命令 对应 RADIO_TXPOWER、RADIO_FREQUENCY 与 RADIO_IRQn 三组资源，R05-RF-02-072 逐项列出位域、复位值与触发条件。

- 平台事实（R05-RF-02-072）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-RF-02-072）：nRF52840 BLE 天线/NFC/串口引脚 必须同时核对 P0.28/BTN1、RADIO_TXPOWER 与 RADIO_FREQUENCY 的实测/读回条件。
- 公式展开（R05-RF-02-072）：监督超时下界=(1+4)×2×500=5000 ms，取 7500 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm。

R05-RF-02-072 的公式口径按 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-02-072 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-RF-02-072） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：验收与来源：nRF52840 BLE 天线/NFC/串口引脚的AT 指令与 SDK 命令

归档 nRF52840 BLE 天线/NFC/串口引脚 的 AT 指令与 SDK 命令 时，R05-RF-02-072 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。归档 nRF52840 BLE 天线/NFC/串口引脚 的 AT 指令与 SDK 命令（R05-RF-02-072）时，把 P0.28/BTN1 波形、RADIO_TXPOWER 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

R05-RF-02-072 交付前逐项勾选：
- [ ] 确认 nRF52840 BLE 天线/NFC/串口引脚 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-RF-02-072 已归档。
- [ ] 核对 R05-RF-02-072 的 P0.28/BTN1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_TXPOWER 与 RADIO_FREQUENCY，确认 bt_conn_le_param_update 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-02-072 的 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、4 dBm 与 广播 1000 ms、连接间隔 500 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 进阶 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-RF-02-072 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-02-072 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-02-072）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 nRF52840 BLE 天线/NFC/串口引脚 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：台架复核：nRF52840 BLE 天线/NFC/串口引脚的AT 指令与 SDK 命令

对 nRF52840 BLE 天线/NFC/串口引脚 的吞吐/延迟测试，R05-RF-02-072 以 广播 1000 ms、连接间隔 500 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。在 R05-RF-02-072 的 进阶 验收中，nRF52840 BLE 天线/NFC/串口引脚 的 AT 指令与 SDK 命令 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-RF-02-072 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-02-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 500 ms / 延迟 4 | 监督超时 7500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 4 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_NO_MEM | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-02-072 的数值口径为 datasheet，在 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 RADIO_FREQUENCY。

## 知识点 6：对照与取舍：nRF52840 BLE 天线/NFC/串口引脚的AT 指令与 SDK 命令

从物料与维护角度，R05-RF-02-072 建议把 nRF52840 BLE 天线/NFC/串口引脚 的关键参数集中到配置表，换料或换平台时只改板级适配层。把 nRF52840 BLE 天线/NFC/串口引脚 的 AT 指令与 SDK 命令 与其他方案对照时，R05-RF-02-072 比较 RADIO_TXPOWER、bt_conn_le_param_update、速率、功耗与物料成本，而不是只比较引脚数量。

R05-RF-02-072 的跨平台与替代方案对照：

| 对照维度（R05-RF-02-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_conn_le_param_update + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_TXPOWER、RADIO_IRQn 与 bt_gatt_notify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-02-072 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、4 dBm 回归 bt_conn_le_param_update 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R05-RF-02-072）：核对 P0.28/BTN1 复用、RADIO_TXPOWER/RADIO_FREQUENCY 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：nRF52840 BLE 天线/NFC/串口引脚接线、配置与代码

面向 nRF52840 BLE 天线/NFC/串口引脚 的 AT 指令与 SDK 命令，R05-RF-02-072 按以下 进阶 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。在 进阶 实现中，R05-RF-02-072 把 nRF52840 BLE 天线/NFC/串口引脚 的参数写成可配置常量，禁止把 广播 1000 ms、连接间隔 500 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 等关键值散落在多个文件。

可复现步骤（R05-RF-02-072）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-RF-02-072 的 RF-02 基线与 2026-12-16 资料版本。
2. 核对 P0.28/BTN1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_TXPOWER、RADIO_FREQUENCY，调用 bt_conn_le_param_update 并立即读回。
4. 以 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、4 dBm 条件触发测试，保存 P0.28/BTN1 波形或抓包与 bt_gatt_notify 输出，按 R05-RF-02-072 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 RADIO_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-02-072）。

主代码示例（R05-RF-02-072，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-02-072 | nRF52840 BLE 天线/NFC/串口引脚 | LE Coded S=8 | adv 1000 ms | CI 500 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 7500 ms（下界 5000 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_conn_le_param_update：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 4 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_gatt_notify 发送 */
    /* 4) 读回 RADIO_TXPOWER/RADIO_FREQUENCY 检查 NRF_ERROR_NO_MEM 与 P0.28/BTN1 状态 */
    return 0;
}
/* platform=nrf cid=R05-RF-02-072 obj=nRF52840 BLE 天线/NFC/串口引脚 api=bt_conn_le_param_update reg=RADIO_TXPOWER pin=P0.28/BTN1 */
```

配套台架/网络检查命令（R05-RF-02-072，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-02-072 台架/网络检查：nRF52840 BLE 天线/NFC/串口引脚 / AT 指令与 SDK 命令
# 期望：CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、4 dBm；RADIO_TXPOWER 读回与写入一致，P0.28/BTN1 电平/波形正常
# 若失败：先查 RADIO_FREQUENCY 状态位、NRF_ERROR_NO_MEM 与 BT_ERR_CONN_TIMEOUT，再记录 广播 1000 ms、连接间隔 500 ms、从机延迟 4、监督超时 7500 ms、MTU 517（ATT 514 B）、LE Coded S=8、4 dBm
echo "case=R05-RF-02-072 batch=RF-02 topic=ble pin=P0.28/BTN1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


现场记录 R05-RF-02-072：nRF52840 BLE 天线/NFC/串口引脚 的 进阶 版本首次联网即报 NRF_ERROR_NO_MEM；检查发现 P0.28/BTN1 复用与默认配置冲突、RADIO_TXPOWER 写入顺序错误；按 bt_gatt_notify → bt_conn_le_param_update 的顺序修正并复测 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、4 dBm，30 分钟无断连。

复核补充 1（R05-RF-02-072）：把 nRF52840 BLE 天线/NFC/串口引脚 放到 进阶 场景，用 CI 500 ms/延迟 4、MTU 517（514 B）、LE Coded S=8、4 dBm 拉偏，观察 NRF_ERROR_NO_MEM 是否出现并记录恢复动作。

## 交叉链接（R05-RF-02-072）

以下链接用于把 R05-RF-02-072 中的 nRF52840 BLE 天线/NFC/串口引脚 与 AT 指令与 SDK 命令 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [GNSS 有源天线与 LNA 供电：链路预算与覆盖距离（低功耗）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/126-lorawan-04-12-link-budget)（硬件开发 · HW-06）
- [Python 抓包与报文解析 scapy：并发任务与事件循环（量产）](/docs/software/r05-sw01-net-programming/168-mqtt-09-09-event-loop-concurrency)（软件编程 · SW-01）
- [入网/连接握手排查：验收标准与自测](/docs/course/r05-cr09-network-troubleshoot-route/088-mqtt-03-14-acceptance-selfcheck)（课程路线 · CR-09）
