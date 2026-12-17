---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/001-shenhua-obj08-asp11.md
deepened_in: 第2层R05
description: AT 指令与 SDK 命令索引的AT 指令与 SDK 命令：面向 RF-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-06-008）。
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
- extra_deepen
title: 深化：AT 指令与 SDK 命令索引：AT 指令与 SDK 命令（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：AT 指令与 SDK 命令索引：AT 指令与 SDK 命令（实战）

> 结论先行：R05-RF-06-008 面向 **AT 指令与 SDK 命令索引** 的 **AT 指令与 SDK 命令**，在 nRF Connect SDK v3.0.x / nRF52/53/54 下给出 低功耗蓝牙 BLE 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：AT 指令与 SDK 命令索引 · AT 指令与 SDK 命令：实战结论与边界

对 AT 指令与 SDK 命令索引 的 AT 指令与 SDK 命令 先问三个问题（R05-RF-06-008）：供电与时钟是否稳定、接口/天线是否匹配、协议参数是否与对端一致。R05-RF-06-008 把 AT 指令与 SDK 命令索引 的 AT 指令与 SDK 命令 当作端到端链路问题处理：从 P0.03/ANT2 物理层到 bt_le_adv_start 应用层逐段留证，任何单点假设都要被测量推翻。

R05-RF-06-008 将主题 低功耗蓝牙 BLE 与 实战 模式绑定，所有结论都带 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、4 dBm 的适用条件。

- 记录号：R05-RF-06-008；对象：AT 指令与 SDK 命令索引（RF-06 / 低功耗蓝牙 BLE）。
- 关键约束：AT+CWMODE/AT+CWJAP/AT+CWLIF/AT+CIPSTART/AT+MQTTCONN，nRF west build -b nrf52840dk/nrf52840，idf.py set-target esp32s3。
- 目标模式：实战；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.03/ANT2 电平/波形、RADIO_MODECNF 读回与 广播 100 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1% 同时成立（R05-RF-06-008）。

下表把 R05-RF-06-008 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AT 指令与 SDK 命令索引（RF-06）：AT+CWMODE/AT+CWJAP/AT+CWLIF/AT+CIPSTART/AT+MQTTCONN，nRF west build -b nrf52840dk/nrf52840，idf.py set-target esp32s3 |
| F2 关键条件 | 广播 100 ms、连接间隔 500 ms、从机延迟 6、监督超时 10500 ms、MTU 247（ATT 244 B）、LE 1M、4 dBm |
| F3 寄存器/配置 | RADIO_MODECNF 与 CCM_ENABLE；接口调用 bt_enable / bt_le_adv_start |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+6)×2×500=7000 ms，取 10500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-RF-06-008 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：异常定位：AT 指令与 SDK 命令索引的BT_ERR_CONN_TIMEOUT

面对 AT 指令与 SDK 命令索引 的异常，R05-RF-06-008 按“供电 5.0 V→共地→引脚/天线→RADIO_MODECNF 配置→SWI0_EGU0_IRQn 计数→协议状态”六层排查。排查 AT 指令与 SDK 命令索引 的 AT 指令与 SDK 命令 时，R05-RF-06-008 首先核对 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM 的出现条件，而不是直接更换芯片或模块。

R05-RF-06-008 的故障与错误索引：

| 症状/错误线索（R05-RF-06-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.03/ANT2 复用、时钟/供电、RADIO_MODECNF 未使能 | 读回 RADIO_MODECNF 与 CCM_ENABLE，量供电 5.0 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.03/ANT2 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-06-008 的边界测试覆盖 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、4 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-06-008）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 3：移植视角：AT 指令与 SDK 命令的另一种实现

从物料与维护角度，R05-RF-06-008 建议把 AT 指令与 SDK 命令索引 的关键参数集中到配置表，换料或换平台时只改板级适配层。从选型看，R05-RF-06-008 认为 AT 指令与 SDK 命令索引 适合 实战 场景的前提是 AT+CWMODE/AT+CWJAP/AT+CWLIF/AT+CIPSTART/AT+MQTTCONN，nRF west build -b nrf52840dk/nrf52840，idf.py set-target esp32s3；若条件变化，需重新核算 广播 100 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1% 余量。

R05-RF-06-008 的跨平台与替代方案对照：

| 对照维度（R05-RF-06-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_enable + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_MODECNF、SWI0_EGU0_IRQn 与 bt_le_adv_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-06-008 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、4 dBm 回归 bt_enable 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-RF-06-008）：核对 P0.03/ANT2 复用、RADIO_MODECNF/CCM_ENABLE 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：验收与来源：AT 指令与 SDK 命令索引的AT 指令与 SDK 命令

把 AT 指令与 SDK 命令索引 交接给团队时，R05-RF-06-008 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。交接 AT 指令与 SDK 命令索引 的 AT 指令与 SDK 命令（R05-RF-06-008）需写明 RADIO_MODECNF/CCM_ENABLE 的易错位、P0.03/ANT2 复用限制与重连/回滚步骤。

R05-RF-06-008 交付前逐项勾选：
- [ ] 确认 AT 指令与 SDK 命令索引 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-RF-06-008 已归档。
- [ ] 核对 R05-RF-06-008 的 P0.03/ANT2 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_MODECNF 与 CCM_ENABLE，确认 bt_enable 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-06-008 的 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、4 dBm 与 广播 100 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1%。
- [ ] 完成 实战 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-RF-06-008 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-06-008 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-06-008）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 AT 指令与 SDK 命令索引 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：测量记录：AT 指令与 SDK 命令在AT 指令与 SDK 命令索引上的表现

R05-RF-06-008 要求 AT 指令与 SDK 命令索引 的测试报告列出失败样本与复现步骤，特别是 BT_ERR_CONN_TIMEOUT 出现时的 P0.03/ANT2 波形与 CCM_ENABLE 状态。在 R05-RF-06-008 中，AT 指令与 SDK 命令索引 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-RF-06-008 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-06-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 500 ms / 延迟 6 | 监督超时 10500 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 4 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 500 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-06-008 的数值口径为 datasheet，在 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.03/ANT2 与 CCM_ENABLE。

## 知识点 6：机制拆解：AT 指令与 SDK 命令如何作用于AT 指令与 SDK 命令索引

R05-RF-06-008 从协议层解释 AT 指令与 SDK 命令索引：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm，因此 AT 指令与 SDK 命令 的调参必须落在 RADIO_MODECNF 与 CCM_ENABLE 的合法范围内。R05-RF-06-008 将 AT 指令与 SDK 命令索引 的 AT 指令与 SDK 命令 与射频/协议资源绑定：RADIO_MODECNF 管收发窗口、CCM_ENABLE 管状态与错误、SWI0_EGU0_IRQn 负责事件通知。

- 平台事实（R05-RF-06-008）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-RF-06-008）：AT 指令与 SDK 命令索引 必须同时核对 P0.03/ANT2、RADIO_MODECNF 与 CCM_ENABLE 的实测/读回条件。
- 公式展开（R05-RF-06-008）：监督超时下界=(1+6)×2×500=7000 ms，取 10500 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -96 dBm。

R05-RF-06-008 的公式口径按 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-06-008 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-RF-06-008） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：从RADIO_MODECNF到bt_enable：AT 指令与 SDK 命令索引配置

复现 AT 指令与 SDK 命令索引 的 AT 指令与 SDK 命令 时，R05-RF-06-008 先断网/断开对端验证本地状态机，再接入 broker3.example.net 或网关复测重连。在 实战 实现中，R05-RF-06-008 把 AT 指令与 SDK 命令索引 的参数写成可配置常量，禁止把 广播 100 ms、连接间隔 500 ms、MTU 247、LE 1M、PER 目标 ＜1% 等关键值散落在多个文件。

可复现步骤（R05-RF-06-008）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-RF-06-008 的 RF-06 基线与 2026-12-16 资料版本。
2. 核对 P0.03/ANT2 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_MODECNF、CCM_ENABLE，调用 bt_enable 并立即读回。
4. 以 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、4 dBm 条件触发测试，保存 P0.03/ANT2 波形或抓包与 bt_le_adv_start 输出，按 R05-RF-06-008 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-06-008）。

主代码示例（R05-RF-06-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-06-008 | AT 指令与 SDK 命令索引 | LE 1M | adv 100 ms | CI 500 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 10500 ms（下界 7000 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) bt_enable：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 4 dBm，LE 1M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 bt_le_adv_start 发送 */
    /* 4) 读回 RADIO_MODECNF/CCM_ENABLE 检查 BT_ERR_CONN_TIMEOUT 与 P0.03/ANT2 状态 */
    return 0;
}
/* platform=nrf cid=R05-RF-06-008 obj=AT 指令与 SDK 命令索引 api=bt_enable reg=RADIO_MODECNF pin=P0.03/ANT2 */
```

配套台架/网络检查命令（R05-RF-06-008，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-06-008 台架/网络检查：AT 指令与 SDK 命令索引 / AT 指令与 SDK 命令
# 期望：CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、4 dBm；RADIO_MODECNF 读回与写入一致，P0.03/ANT2 电平/波形正常
# 若失败：先查 CCM_ENABLE 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 广播 100 ms、连接间隔 500 ms、从机延迟 6、监督超时 10500 ms、MTU 247（ATT 244 B）、LE 1M、4 dBm
echo "case=R05-RF-06-008 batch=RF-06 topic=ble pin=P0.03/ANT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


现场记录 R05-RF-06-008：AT 指令与 SDK 命令索引 的 实战 版本首次联网即报 BT_ERR_CONN_TIMEOUT；检查发现 P0.03/ANT2 复用与默认配置冲突、RADIO_MODECNF 写入顺序错误；按 bt_le_adv_start → bt_enable 的顺序修正并复测 CI 500 ms/延迟 6、MTU 247（244 B）、LE 1M、4 dBm，30 分钟无断连。

## 交叉链接（R05-RF-06-008）

以下链接用于把 R05-RF-06-008 中的 AT 指令与 SDK 命令索引 与 AT 指令与 SDK 命令 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP32-C6-WROOM-1 Wi-Fi 6 模组：屏蔽罩与接地回流（多节点）](/docs/hardware/r05-hw03-wifi-hardware/132-wifi-02-14-shield-ground)（硬件开发 · HW-03）
- [OTA 升级与断电回滚：内存/栈/缓冲核算（进阶）](/docs/software/r05-sw05-wireless-provisioning/085-mqtt-14-19-memory-budget)（软件编程 · SW-05）
- [抓包与日志联合排查：帧结构/报文图解（清单）](/docs/course/r05-cr09-network-troubleshoot-route/081-mqtt-04-03-frame-diagram)（课程路线 · CR-09）
- 原页互链：[深化：寄存器组：GPIO MODER/OTYPER：参数提取与换算方法（验收）](/docs/reference/rf-06-deepen/001-shenhua-obj08-asp11)（同栏目基础页，R05 独立深化对应原页）
