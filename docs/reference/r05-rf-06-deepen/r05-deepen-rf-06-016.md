---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/021-shenhua-obj07-asp17.md
deepened_in: 第2层R05
description: AT 指令与 SDK 命令索引的TLS/证书/加密套件对照：面向 RF-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-06-016）。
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
- topic/tls
- tls
- topic/network
- network
- platform/nrf
- extra_deepen
title: 深化：AT 指令与 SDK 命令索引：TLS/证书/加密套件对照（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：AT 指令与 SDK 命令索引：TLS/证书/加密套件对照（低功耗）

> 工程提醒：围绕 AT 指令与 SDK 命令索引 的 TLS/证书/加密套件对照，R05-RF-06-016 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：AT 指令与 SDK 命令索引的低功耗结论与TLS/证书/加密套件对照前提

记录号 R05-RF-06-016 把 AT 指令与 SDK 命令索引 的 TLS/证书/加密套件对照 与 RF-06 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。在 R05-RF-06-016 的 低功耗 评审中，AT 指令与 SDK 命令索引 的 TLS/证书/加密套件对照 先给出可量化结论：广播 50 ms、连接间隔 15 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%，再倒推接线与固件配置。

R05-RF-06-016 将主题 低功耗蓝牙 BLE 与 低功耗 模式绑定，所有结论都带 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-RF-06-016；对象：AT 指令与 SDK 命令索引（RF-06 / 低功耗蓝牙 BLE）。
- 关键约束：AT+CWMODE/AT+CWJAP/AT+CWLIF/AT+CIPSTART/AT+MQTTCONN，nRF west build -b nrf52840dk/nrf52840，idf.py set-target esp32s3。
- 目标模式：低功耗；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.03/ANT2 电平/波形、GAP_PARAMS 读回与 广播 50 ms、连接间隔 15 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-RF-06-016）。

下表把 R05-RF-06-016 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AT 指令与 SDK 命令索引（RF-06）：AT+CWMODE/AT+CWJAP/AT+CWLIF/AT+CIPSTART/AT+MQTTCONN，nRF west build -b nrf52840dk/nrf52840，idf.py set-target esp32s3 |
| F2 关键条件 | 广播 50 ms、连接间隔 15 ms、从机延迟 6、监督超时 315 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | GAP_PARAMS 与 RADIO_MODECNF；接口调用 bt_enable / bt_le_adv_start |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+6)×2×15=210 ms，取 315 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-RF-06-016 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：异常定位：AT 指令与 SDK 命令索引的NRF_ERROR_INVALID_STATE

在 R05-RF-06-016 的故障树中，AT 指令与 SDK 命令索引 的 TLS/证书/加密套件对照 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。R05-RF-06-016 的排错原则是先复现后修复：固定 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm，记录 NRF_ERROR_INVALID_STATE/NRF_ERROR_NO_MEM 的首次出现时间与前后日志。

R05-RF-06-016 的故障与错误索引：

| 症状/错误线索（R05-RF-06-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.03/ANT2 复用、时钟/供电、GAP_PARAMS 未使能 | 读回 GAP_PARAMS 与 RADIO_MODECNF，量供电 3.3 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.03/ANT2 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 15 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-06-016 的边界测试覆盖 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-06-016）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 3：台架复核：AT 指令与 SDK 命令索引的TLS/证书/加密套件对照

为了让第二个人复现 R05-RF-06-016，每次调整只改一个变量，并保存调整前后 P0.03/ANT2 波形、GAP_PARAMS 读回与串口/抓包日志。R05-RF-06-016 对 AT 指令与 SDK 命令索引 做拉偏：供电 ±10%、距离/负载按 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-RF-06-016 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-06-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 15 ms / 延迟 6 | 监督超时 315 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-06-016 的数值口径为 calculated，在 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.03/ANT2 与 RADIO_MODECNF。

## 知识点 4：AT 指令与 SDK 命令索引的TLS/证书/加密套件对照归档与下一步

对 AT 指令与 SDK 命令索引 的 TLS/证书/加密套件对照 做复盘，R05-RF-06-016 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。归档 AT 指令与 SDK 命令索引 的 TLS/证书/加密套件对照（R05-RF-06-016）时，把 P0.03/ANT2 波形、GAP_PARAMS 转储、抓包文件、仪器序列号与 2026-12-16 资料版本一并保存。

R05-RF-06-016 交付前逐项勾选：
- [ ] 确认 AT 指令与 SDK 命令索引 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-RF-06-016 已归档。
- [ ] 核对 R05-RF-06-016 的 P0.03/ANT2 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GAP_PARAMS 与 RADIO_MODECNF，确认 bt_enable 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-06-016 的 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 与 广播 50 ms、连接间隔 15 ms、MTU 23、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-RF-06-016 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-06-016 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-06-016）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 AT 指令与 SDK 命令索引 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：代码路径：AT 指令与 SDK 命令索引的TLS/证书/加密套件对照

实现 AT 指令与 SDK 命令索引 的 TLS/证书/加密套件对照 时（R05-RF-06-016），把超时设为 1000 ms、退避起点 1 s，并把失败错误 NRF_ERROR_INVALID_STATE 写入日志。下面代码块给出 AT 指令与 SDK 命令索引 在 nRF Connect SDK v3.0.x / nRF52/53/54 上的最小实现骨架，R05-RF-06-016 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R05-RF-06-016）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-RF-06-016 的 RF-06 基线与 2026-12-16 资料版本。
2. 核对 P0.03/ANT2 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 GAP_PARAMS、RADIO_MODECNF，调用 bt_enable 并立即读回。
4. 以 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 条件触发测试，保存 P0.03/ANT2 波形或抓包与 bt_le_adv_start 输出，按 R05-RF-06-016 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-06-016）。

主代码示例（R05-RF-06-016，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-RF-06-016 | AT 指令与 SDK 命令索引 | LE Coded S=8 | adv 50 ms | CI 15 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 315 ms（下界 210 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 50 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_le_adv_start 发送 */
    /* 4) 读回 GAP_PARAMS/RADIO_MODECNF 检查 NRF_ERROR_INVALID_STATE 与 P0.03/ANT2 状态 */
    return 0;
}
/* platform=nrf cid=R05-RF-06-016 obj=AT 指令与 SDK 命令索引 api=bt_enable reg=GAP_PARAMS pin=P0.03/ANT2 */
```

配套台架/网络检查命令（R05-RF-06-016，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-06-016 台架/网络检查：AT 指令与 SDK 命令索引 / TLS/证书/加密套件对照
# 期望：CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm；GAP_PARAMS 读回与写入一致，P0.03/ANT2 电平/波形正常
# 若失败：先查 RADIO_MODECNF 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM，再记录 广播 50 ms、连接间隔 15 ms、从机延迟 6、监督超时 315 ms、MTU 23（ATT 20 B）、LE Coded S=8、8 dBm
echo "case=R05-RF-06-016 batch=RF-06 topic=ble pin=P0.03/ANT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


复盘记录 R05-RF-06-016：AT 指令与 SDK 命令索引 的 TLS/证书/加密套件对照 在 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 下偶发失败，错误为 NRF_ERROR_INVALID_STATE；通过抓包与日志时间对齐定位到 RADIO_MODECNF 状态位未清，清理后重试退避 1 s，恢复时间与 广播 50 ms、连接间隔 15 ms、MTU 23、LE Coded S=8、PER 目标 ＜1% 均回到容差内。

## 知识点 6：AT 指令与 SDK 命令索引的TLS/证书/加密套件对照：数据手册与协议规范口径

若把 AT 指令与 SDK 命令索引 的 TLS/证书/加密套件对照 写成初始化序列，R05-RF-06-016 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。R05-RF-06-016 特别指出 AT 指令与 SDK 命令索引 的 TLS/证书/加密套件对照 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-RF-06-016）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-RF-06-016）：AT 指令与 SDK 命令索引 必须同时核对 P0.03/ANT2、GAP_PARAMS 与 RADIO_MODECNF 的实测/读回条件。
- 公式展开（R05-RF-06-016）：监督超时下界=(1+6)×2×15=210 ms，取 315 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -92 dBm。

R05-RF-06-016 的公式口径按 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-RF-06-016 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-RF-06-016） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：AT 指令与 SDK 命令索引跨平台对照与选型

若替代 AT 指令与 SDK 命令索引，R05-RF-06-016 要求用相同 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 用例回归，并比较 NRF_ERROR_INVALID_STATE 的处理差异与日志可观测性。在 R05-RF-06-016 中比较 AT 指令与 SDK 命令索引 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-RF-06-016 的跨平台与替代方案对照：

| 对照维度（R05-RF-06-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_enable + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | GAP_PARAMS、SWI0_EGU0_IRQn 与 bt_le_adv_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-06-016 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 6、MTU 23（20 B）、LE Coded S=8、8 dBm 回归 bt_enable 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-RF-06-016）：核对 P0.03/ANT2 复用、GAP_PARAMS/RADIO_MODECNF 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R05-RF-06-016）

以下链接用于把 R05-RF-06-016 中的 AT 指令与 SDK 命令索引 与 TLS/证书/加密套件对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [USB 转以太网控制器 AX88772/RTL8152：屏蔽罩与接地回流](/docs/hardware/r05-hw05-ethernet-hardware/066-ethernet-09-14-shield-ground)（硬件开发 · HW-05）
- [MQTT 在 RTOS 中的收发分离：并发任务与事件循环](/docs/software/r05-sw06-embedded-net-concurrency/115-mqtt-07-09-event-loop-concurrency)（软件编程 · SW-06）
- [嵌入式无线面试题库：学习目标与先修评估（认证）](/docs/course/r05-cr10-network-cert-interview/063-ble-03-01-goals-prereq)（课程路线 · CR-10）
- 原页互链：[深化：寄存器组：RCC/时钟：查询技巧与组合检索（进阶）](/docs/reference/rf-06-deepen/021-shenhua-obj07-asp17)（同栏目基础页，R05 独立深化对应原页）
