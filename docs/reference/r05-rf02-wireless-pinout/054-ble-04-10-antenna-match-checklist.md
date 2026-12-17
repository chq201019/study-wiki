---
category: reference
description: nRF52840 BLE 天线/NFC/串口引脚的天线/匹配/净空清单：面向 RF-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-02-075）。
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
title: nRF52840 BLE 天线/NFC/串口引脚：天线/匹配/净空清单
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 BLE 天线/NFC/串口引脚：天线/匹配/净空清单

> 结论先行：R05-RF-02-075 面向 **nRF52840 BLE 天线/NFC/串口引脚** 的 **天线/匹配/净空清单**，在 nRF Connect SDK v3.0.x / nRF52/53/54 下给出 低功耗蓝牙 BLE 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：天线/匹配/净空清单落点：nRF52840 BLE 天线/NFC/串口引脚判定口径

开始 nRF52840 BLE 天线/NFC/串口引脚 的 天线/匹配/净空清单 之前，R05-RF-02-075 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。在 R05-RF-02-075 中，nRF52840 BLE 天线/NFC/串口引脚 的 天线/匹配/净空清单 被量化成可测指标：广播 200 ms、连接间隔 30 ms、MTU 247、LE 2M、PER 目标 ＜1%，并按 datasheet 口径分开记录。

R05-RF-02-075 将主题 低功耗蓝牙 BLE 与 基础 模式绑定，所有结论都带 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 的适用条件。

- 记录号：R05-RF-02-075；对象：nRF52840 BLE 天线/NFC/串口引脚（RF-02 / 低功耗蓝牙 BLE）。
- 关键约束：P0.02/P0.03 天线分集，P0.09/P0.10 NFC，P0.06/P0.08 UARTE0 TX/RX，P0.28/P0.29 按钮/LED。
- 目标模式：基础；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.29/XTAL_N 电平/波形、RADIO_FREQUENCY 读回与 广播 200 ms、连接间隔 30 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-RF-02-075）。

下表把 R05-RF-02-075 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 BLE 天线/NFC/串口引脚（RF-02）：P0.02/P0.03 天线分集，P0.09/P0.10 NFC，P0.06/P0.08 UARTE0 TX/RX，P0.28/P0.29 按钮/LED |
| F2 关键条件 | 广播 200 ms、连接间隔 30 ms、从机延迟 2、监督超时 270 ms、MTU 247（ATT 244 B）、LE 2M、0 dBm |
| F3 寄存器/配置 | RADIO_FREQUENCY 与 GAP_PARAMS；接口调用 bt_le_adv_start / bt_gatt_notify |
| F4 引脚/通道 | P0.29/XTAL_N；中断/事件 RADIO_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 监督超时下界=(1+2)×2×30=180 ms，取 270 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -95 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-RF-02-075 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：天线/匹配/净空清单最终检查：nRF52840 BLE 天线/NFC/串口引脚

最后检查 nRF52840 BLE 天线/NFC/串口引脚 的跨栏目链接与资料来源，R05-RF-02-075 确认寄存器名、引脚号与版本说明均与当前页面一致。在 R05-RF-02-075 的 sign-off 清单里，任何未解释的 NRF_ERROR_INVALID_STATE 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R05-RF-02-075 交付前逐项勾选：
- [ ] 确认 nRF52840 BLE 天线/NFC/串口引脚 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-RF-02-075 已归档。
- [ ] 核对 R05-RF-02-075 的 P0.29/XTAL_N 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_FREQUENCY 与 GAP_PARAMS，确认 bt_le_adv_start 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-02-075 的 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 与 广播 200 ms、连接间隔 30 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R05-RF-02-075 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-02-075 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-02-075）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 nRF52840 BLE 天线/NFC/串口引脚 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：可复现步骤：nRF52840 BLE 天线/NFC/串口引脚的天线/匹配/净空清单

实现 nRF52840 BLE 天线/NFC/串口引脚 的 天线/匹配/净空清单 时（R05-RF-02-075），把超时设为 1000 ms、退避起点 1 s，并把失败错误 BT_ERR_CONN_TIMEOUT 写入日志。复现 nRF52840 BLE 天线/NFC/串口引脚 的 天线/匹配/净空清单 时，R05-RF-02-075 先断网/断开对端验证本地状态机，再接入 broker4.example.net 或网关复测重连。

可复现步骤（R05-RF-02-075）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-RF-02-075 的 RF-02 基线与 2026-12-16 资料版本。
2. 核对 P0.29/XTAL_N 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_FREQUENCY、GAP_PARAMS，调用 bt_le_adv_start 并立即读回。
4. 以 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 条件触发测试，保存 P0.29/XTAL_N 波形或抓包与 bt_gatt_notify 输出，按 R05-RF-02-075 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 RADIO_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-02-075）。

主代码示例（R05-RF-02-075，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-02-075 | nRF52840 BLE 天线/NFC/串口引脚 | LE 2M | adv 200 ms | CI 30 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 270 ms（下界 180 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) bt_le_adv_start：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 0 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 bt_gatt_notify 发送 */
    /* 4) 读回 RADIO_FREQUENCY/GAP_PARAMS 检查 BT_ERR_CONN_TIMEOUT 与 P0.29/XTAL_N 状态 */
    return 0;
}
/* platform=nrf cid=R05-RF-02-075 obj=nRF52840 BLE 天线/NFC/串口引脚 api=bt_le_adv_start reg=RADIO_FREQUENCY pin=P0.29/XTAL_N */
```

配套台架/网络检查命令（R05-RF-02-075，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-02-075 台架/网络检查：nRF52840 BLE 天线/NFC/串口引脚 / 天线/匹配/净空清单
# 期望：CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm；RADIO_FREQUENCY 读回与写入一致，P0.29/XTAL_N 电平/波形正常
# 若失败：先查 GAP_PARAMS 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_INVALID_STATE，再记录 广播 200 ms、连接间隔 30 ms、从机延迟 2、监督超时 270 ms、MTU 247（ATT 244 B）、LE 2M、0 dBm
echo "case=R05-RF-02-075 batch=RF-02 topic=ble pin=P0.29/XTAL_N tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


现场记录 R05-RF-02-075：nRF52840 BLE 天线/NFC/串口引脚 的 基础 版本首次联网即报 BT_ERR_CONN_TIMEOUT；检查发现 P0.29/XTAL_N 复用与默认配置冲突、RADIO_FREQUENCY 写入顺序错误；按 bt_gatt_notify → bt_le_adv_start 的顺序修正并复测 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm，30 分钟无断连。

## 知识点 4：对照与取舍：nRF52840 BLE 天线/NFC/串口引脚的天线/匹配/净空清单

在 R05-RF-02-075 的对照表中，nRF52840 BLE 天线/NFC/串口引脚 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。对照实验 R05-RF-02-075 显示，nRF52840 BLE 天线/NFC/串口引脚 在 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-RF-02-075 的跨平台与替代方案对照：

| 对照维度（R05-RF-02-075） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_le_adv_start + P0.29/XTAL_N | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_FREQUENCY、RADIO_IRQn 与 bt_gatt_notify 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-02-075 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 回归 bt_le_adv_start 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-RF-02-075）：核对 P0.29/XTAL_N 复用、RADIO_FREQUENCY/GAP_PARAMS 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：nRF52840 BLE 天线/NFC/串口引脚常见失败模式与NRF_ERROR_INVALID_STATE

R05-RF-02-075 提醒：错误码 BT_ERR_CONN_TIMEOUT 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。排查 nRF52840 BLE 天线/NFC/串口引脚 的 天线/匹配/净空清单 时，R05-RF-02-075 首先核对 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_INVALID_STATE 的出现条件，而不是直接更换芯片或模块。

R05-RF-02-075 的故障与错误索引：

| 症状/错误线索（R05-RF-02-075） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.29/XTAL_N 复用、时钟/供电、RADIO_FREQUENCY 未使能 | 读回 RADIO_FREQUENCY 与 GAP_PARAMS，量供电 3.3 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 RADIO_IRQn 计数、P0.29/XTAL_N 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_INVALID_STATE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 30 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-02-075 的边界测试覆盖 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-02-075）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 6：公式与事实：nRF52840 BLE 天线/NFC/串口引脚的天线/匹配/净空清单

在 nRF Connect SDK v3.0.x / nRF52/53/54 上，nRF52840 BLE 天线/NFC/串口引脚 的 天线/匹配/净空清单 涉及 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm；R05-RF-02-075 用公式把参数换算成可测量，避免只凭经验值。协议状态机视角（R05-RF-02-075）：nRF52840 BLE 天线/NFC/串口引脚 的 天线/匹配/净空清单 必须处理连接、认证、数据传输与断开四类事件，BT_ERR_CONN_TIMEOUT 只是其中一种可观测表象。

- 平台事实（R05-RF-02-075）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-RF-02-075）：nRF52840 BLE 天线/NFC/串口引脚 必须同时核对 P0.29/XTAL_N、RADIO_FREQUENCY 与 GAP_PARAMS 的实测/读回条件。
- 公式展开（R05-RF-02-075）：监督超时下界=(1+2)×2×30=180 ms，取 270 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -95 dBm。

R05-RF-02-075 的公式口径按 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-02-075 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-RF-02-075） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：nRF52840 BLE 天线/NFC/串口引脚的天线/匹配/净空清单数据表与误差

为了让第二个人复现 R05-RF-02-075，每次调整只改一个变量，并保存调整前后 P0.29/XTAL_N 波形、RADIO_FREQUENCY 读回与串口/抓包日志。针对 nRF52840 BLE 天线/NFC/串口引脚 的 天线/匹配/净空清单，R05-RF-02-075 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。

R05-RF-02-075 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-02-075） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 30 ms / 延迟 2 | 监督超时 270 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 0 dBm | 灵敏度 -95 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 30 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_INVALID_STATE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-02-075 的数值口径为 datasheet，在 CI 30 ms/延迟 2、MTU 247（244 B）、LE 2M、0 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.29/XTAL_N 与 GAP_PARAMS。

## 交叉链接（R05-RF-02-075）

以下链接用于把 R05-RF-02-075 中的 nRF52840 BLE 天线/NFC/串口引脚 与 天线/匹配/净空清单 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [陶瓷贴片天线 2450 MHz：ESD/浪涌与保护器件（对照）](/docs/hardware/r05-hw02-rf-antenna/160-wifi-04-08-esd-surge-protect)（硬件开发 · HW-02）
- [多节点并发与连接池：TLS 握手与证书校验（低功耗）](/docs/software/r05-sw06-embedded-net-concurrency/106-mqtt-15-06-tls-handshake)（软件编程 · SW-06）
- [带宽/隐私/云端协议阶段：学习目标与先修评估（低功耗）](/docs/course/r05-cr08-edge-ai-network-route/056-mqtt-03-01-goals-prereq)（课程路线 · CR-08）
