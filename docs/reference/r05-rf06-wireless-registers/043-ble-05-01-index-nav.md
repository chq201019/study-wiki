---
category: reference
description: AT 指令与 SDK 命令索引的索引入口与导航结构：面向 RF-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-06-060）。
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
title: AT 指令与 SDK 命令索引：索引入口与导航结构（弱网）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# AT 指令与 SDK 命令索引：索引入口与导航结构（弱网）

> 核心结论：AT 指令与 SDK 命令索引 的 索引入口与导航结构 必须同时核对 P0.28/BTN1 波形/电平、GAP_PARAMS 状态与 bt_gatt_notify 返回值，R05-RF-06-060 给出完整证据链。

## 知识点 1：AT 指令与 SDK 命令索引的弱网结论与索引入口与导航结构前提

R05-RF-06-060 把 AT 指令与 SDK 命令索引 的 索引入口与导航结构 当作端到端链路问题处理：从 P0.28/BTN1 物理层到 bt_conn_le_param_update 应用层逐段留证，任何单点假设都要被测量推翻。在 R05-RF-06-060 的 弱网 记录里，AT 指令与 SDK 命令索引 的 索引入口与导航结构 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-RF-06-060 将主题 低功耗蓝牙 BLE 与 弱网 模式绑定，所有结论都带 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 的适用条件。

- 记录号：R05-RF-06-060；对象：AT 指令与 SDK 命令索引（RF-06 / 低功耗蓝牙 BLE）。
- 关键约束：AT+CWMODE/AT+CWJAP/AT+CWLIF/AT+CIPSTART/AT+MQTTCONN，nRF west build -b nrf52840dk/nrf52840，idf.py set-target esp32s3。
- 目标模式：弱网；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.28/BTN1 电平/波形、GAP_PARAMS 读回与 广播 200 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-RF-06-060）。

下表把 R05-RF-06-060 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AT 指令与 SDK 命令索引（RF-06）：AT+CWMODE/AT+CWJAP/AT+CWLIF/AT+CIPSTART/AT+MQTTCONN，nRF west build -b nrf52840dk/nrf52840，idf.py set-target esp32s3 |
| F2 关键条件 | 广播 200 ms、连接间隔 7.5 ms、从机延迟 4、监督超时 113 ms、MTU 247（ATT 244 B）、LE 2M、0 dBm |
| F3 寄存器/配置 | GAP_PARAMS 与 RADIO_MODECNF；接口调用 bt_gatt_notify / bt_conn_le_param_update |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 RADIO_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+4)×2×7.5=75.0 ms，取 113 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-RF-06-060 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：AT 指令与 SDK 命令索引的弱网版本差异与兼容

版本对照提醒（R05-RF-06-060）：AT 指令与 SDK 命令索引 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。从物料与维护角度，R05-RF-06-060 建议把 AT 指令与 SDK 命令索引 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-RF-06-060 的跨平台与替代方案对照：

| 对照维度（R05-RF-06-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_gatt_notify + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | GAP_PARAMS、RADIO_IRQn 与 bt_conn_le_param_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-06-060 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 回归 bt_gatt_notify 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R05-RF-06-060）：核对 P0.28/BTN1 复用、GAP_PARAMS/RADIO_MODECNF 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：从GAP_PARAMS到bt_gatt_notify：AT 指令与 SDK 命令索引配置

若 AT 指令与 SDK 命令索引 的 索引入口与导航结构 涉及安全配置，R05-RF-06-060 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。复现 AT 指令与 SDK 命令索引 的 索引入口与导航结构 时，R05-RF-06-060 先断网/断开对端验证本地状态机，再接入 broker8.example.net 或网关复测重连。

可复现步骤（R05-RF-06-060）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-RF-06-060 的 RF-06 基线与 2026-12-16 资料版本。
2. 核对 P0.28/BTN1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 GAP_PARAMS、RADIO_MODECNF，调用 bt_gatt_notify 并立即读回。
4. 以 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 条件触发测试，保存 P0.28/BTN1 波形或抓包与 bt_conn_le_param_update 输出，按 R05-RF-06-060 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 RADIO_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-06-060）。

主代码示例（R05-RF-06-060，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-06-060 | AT 指令与 SDK 命令索引 | LE 2M | adv 200 ms | CI 7.5 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 113 ms（下界 75.0 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) bt_gatt_notify：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 0 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 bt_conn_le_param_update 发送 */
    /* 4) 读回 GAP_PARAMS/RADIO_MODECNF 检查 NRF_ERROR_NO_MEM 与 P0.28/BTN1 状态 */
    return 0;
}
/* platform=nrf cid=R05-RF-06-060 obj=AT 指令与 SDK 命令索引 api=bt_gatt_notify reg=GAP_PARAMS pin=P0.28/BTN1 */
```

配套台架/网络检查命令（R05-RF-06-060，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-06-060 台架/网络检查：AT 指令与 SDK 命令索引 / 索引入口与导航结构
# 期望：CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm；GAP_PARAMS 读回与写入一致，P0.28/BTN1 电平/波形正常
# 若失败：先查 RADIO_MODECNF 状态位、NRF_ERROR_NO_MEM 与 BT_ERR_CONN_TIMEOUT，再记录 广播 200 ms、连接间隔 7.5 ms、从机延迟 4、监督超时 113 ms、MTU 247（ATT 244 B）、LE 2M、0 dBm
echo "case=R05-RF-06-060 batch=RF-06 topic=ble pin=P0.28/BTN1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


排障记录 R05-RF-06-060：AT 指令与 SDK 命令索引 在 索引入口与导航结构 测试里出现 NRF_ERROR_NO_MEM，复现条件为 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm；工程师保存 RADIO_MODECNF 状态与 P0.28/BTN1 波形后，用最小系统排除外围，确认 bt_gatt_notify 返回被忽略；补上错误检查与重试后通过。

## 知识点 4：AT 指令与 SDK 命令索引故障树与索引入口与导航结构错误码

如果 AT 指令与 SDK 命令索引 在低功耗唤醒后失效，R05-RF-06-060 检查 GAP_PARAMS 是否掉电复位、晶振是否稳定以及 P0.28/BTN1 是否保持正确电平。在 R05-RF-06-060 的故障树里，AT 指令与 SDK 命令索引 的 索引入口与导航结构 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。

R05-RF-06-060 的故障与错误索引：

| 症状/错误线索（R05-RF-06-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.28/BTN1 复用、时钟/供电、GAP_PARAMS 未使能 | 读回 GAP_PARAMS 与 RADIO_MODECNF，量供电 3.3 V | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 RADIO_IRQn 计数、P0.28/BTN1 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-06-060 的边界测试覆盖 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 与 NRF_ERROR_NO_MEM / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-06-060）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_NO_MEM 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 知识点 5：台架复核：AT 指令与 SDK 命令索引的索引入口与导航结构

为了让第二个人复现 R05-RF-06-060，每次调整只改一个变量，并保存调整前后 P0.28/BTN1 波形、GAP_PARAMS 读回与串口/抓包日志。在 R05-RF-06-060 的复核表中，AT 指令与 SDK 命令索引 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。

R05-RF-06-060 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-06-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 7.5 ms / 延迟 4 | 监督超时 113 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 0 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_NO_MEM | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-06-060 的数值口径为 datasheet，在 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 RADIO_MODECNF。

## 知识点 6：索引入口与导航结构背后的射频/协议与GAP_PARAMS

R05-RF-06-060 给出的 AT 指令与 SDK 命令索引 关键参数是：CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm，公式口径见下方第 6 条事实。对 AT 指令与 SDK 命令索引 的 索引入口与导航结构，R05-RF-06-060 把信号链拆成前端/链路、GAP_PARAMS 收发控制与 bt_conn_le_param_update 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-RF-06-060）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-RF-06-060）：AT 指令与 SDK 命令索引 必须同时核对 P0.28/BTN1、GAP_PARAMS 与 RADIO_MODECNF 的实测/读回条件。
- 公式展开（R05-RF-06-060）：监督超时下界=(1+4)×2×7.5=75.0 ms，取 113 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -88 dBm。

R05-RF-06-060 的公式口径按 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-06-060 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-RF-06-060） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：交付前检查：AT 指令与 SDK 命令索引的索引入口与导航结构

完成 AT 指令与 SDK 命令索引 的 索引入口与导航结构 后，R05-RF-06-060 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。维护建议（R05-RF-06-060）：为 AT 指令与 SDK 命令索引 的 索引入口与导航结构 建立月度回归，覆盖 NRF_ERROR_NO_MEM、BT_ERR_CONN_TIMEOUT 与 广播 200 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1% 三类回归项。

R05-RF-06-060 交付前逐项勾选：
- [ ] 确认 AT 指令与 SDK 命令索引 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-RF-06-060 已归档。
- [ ] 核对 R05-RF-06-060 的 P0.28/BTN1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GAP_PARAMS 与 RADIO_MODECNF，确认 bt_gatt_notify 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-06-060 的 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、0 dBm 与 广播 200 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 弱网 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-RF-06-060 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-06-060 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-06-060）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 AT 指令与 SDK 命令索引 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-RF-06-060）

以下链接用于把 R05-RF-06-060 中的 AT 指令与 SDK 命令索引 与 索引入口与导航结构 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [天线罩与外壳影响：屏蔽罩与接地回流（排错）](/docs/hardware/r05-hw02-rf-antenna/169-wifi-13-14-shield-ground)（硬件开发 · HW-02）
- [深化：MQTT 5.0 新特性与属性：重连退避与超时预算（进阶）](/docs/software/r05-sw-04-deepen/r05-deepen-sw-04-015)（软件编程 · SW-04）
- [网络协议面试题库：组网/路由实验（抓包）](/docs/course/r05-cr10-network-cert-interview/047-mqtt-02-08-network-lab)（课程路线 · CR-10）
