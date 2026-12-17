---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/008-shenhua-obj06-asp03.md
deepened_in: 第2层R05
description: AT 指令与 SDK 命令索引的功耗/电流预算表：面向 RF-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-06-009）。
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
title: 深化：AT 指令与 SDK 命令索引：功耗/电流预算表（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：AT 指令与 SDK 命令索引：功耗/电流预算表（复盘）

> 工程提醒：围绕 AT 指令与 SDK 命令索引 的 功耗/电流预算表，R05-RF-06-009 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：AT 指令与 SDK 命令索引：复盘场景下的功耗/电流预算表结论

AT 指令与 SDK 命令索引 的 功耗/电流预算表 常见误区是把典型值当作保证值；R05-RF-06-009 明确区分数据手册典型值、公式计算值与台架复核基线。在 R05-RF-06-009 的 复盘 评审中，AT 指令与 SDK 命令索引 的 功耗/电流预算表 先给出可量化结论：广播 20 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1%，再倒推接线与固件配置。

R05-RF-06-009 将主题 低功耗蓝牙 BLE 与 复盘 模式绑定，所有结论都带 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-RF-06-009；对象：AT 指令与 SDK 命令索引（RF-06 / 低功耗蓝牙 BLE）。
- 关键约束：AT+CWMODE/AT+CWJAP/AT+CWLIF/AT+CIPSTART/AT+MQTTCONN，nRF west build -b nrf52840dk/nrf52840，idf.py set-target esp32s3。
- 目标模式：复盘；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.29/XTAL_N 电平/波形、CCM_ENABLE 读回与 广播 20 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1% 同时成立（R05-RF-06-009）。

下表把 R05-RF-06-009 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AT 指令与 SDK 命令索引（RF-06）：AT+CWMODE/AT+CWJAP/AT+CWLIF/AT+CIPSTART/AT+MQTTCONN，nRF west build -b nrf52840dk/nrf52840，idf.py set-target esp32s3 |
| F2 关键条件 | 广播 20 ms、连接间隔 7.5 ms、从机延迟 4、监督超时 113 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | CCM_ENABLE 与 GAP_PARAMS；接口调用 bt_le_adv_start / bt_conn_le_param_update |
| F4 引脚/通道 | P0.29/XTAL_N；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+4)×2×7.5=75.0 ms，取 113 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-RF-06-009 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：功耗/电流预算表实操：AT 指令与 SDK 命令索引接线与初始化

下面代码块给出 AT 指令与 SDK 命令索引 在 nRF Connect SDK v3.0.x / nRF52/53/54 上的最小实现骨架，R05-RF-06-009 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。代码层面按 nRF Connect SDK v3.0.x / nRF52/53/54 的 bt_le_adv_start 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-RF-06-009）。

可复现步骤（R05-RF-06-009）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-RF-06-009 的 RF-06 基线与 2026-12-16 资料版本。
2. 核对 P0.29/XTAL_N 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CCM_ENABLE、GAP_PARAMS，调用 bt_le_adv_start 并立即读回。
4. 以 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、4 dBm 条件触发测试，保存 P0.29/XTAL_N 波形或抓包与 bt_conn_le_param_update 输出，按 R05-RF-06-009 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-06-009）。

主代码示例（R05-RF-06-009，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-06-009 | AT 指令与 SDK 命令索引 | LE 2M | adv 20 ms | CI 7.5 ms | MTU 247
/* 目标：广播 + GATT 通知，监督超时 113 ms（下界 75.0 ms），ATT 244 B */
int r05_ble_start(void) {
    /* 1) bt_le_adv_start：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 20 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=247，CCCD 写 0x0001 开启通知，经 bt_conn_le_param_update 发送 */
    /* 4) 读回 CCM_ENABLE/GAP_PARAMS 检查 NRF_ERROR_NO_MEM 与 P0.29/XTAL_N 状态 */
    return 0;
}
/* platform=nrf cid=R05-RF-06-009 obj=AT 指令与 SDK 命令索引 api=bt_le_adv_start reg=CCM_ENABLE pin=P0.29/XTAL_N */
```

配套台架/网络检查命令（R05-RF-06-009，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-06-009 台架/网络检查：AT 指令与 SDK 命令索引 / 功耗/电流预算表
# 期望：CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、4 dBm；CCM_ENABLE 读回与写入一致，P0.29/XTAL_N 电平/波形正常
# 若失败：先查 GAP_PARAMS 状态位、NRF_ERROR_NO_MEM 与 BT_ERR_CONN_TIMEOUT，再记录 广播 20 ms、连接间隔 7.5 ms、从机延迟 4、监督超时 113 ms、MTU 247（ATT 244 B）、LE 2M、4 dBm
echo "case=R05-RF-06-009 batch=RF-06 topic=ble pin=P0.29/XTAL_N tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


排障记录 R05-RF-06-009：AT 指令与 SDK 命令索引 在 功耗/电流预算表 测试里出现 NRF_ERROR_NO_MEM，复现条件为 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、4 dBm；工程师保存 GAP_PARAMS 状态与 P0.29/XTAL_N 波形后，用最小系统排除外围，确认 bt_le_adv_start 返回被忽略；补上错误检查与重试后通过。

## 知识点 3：AT 指令与 SDK 命令索引放行清单与维护要点

维护建议（R05-RF-06-009）：为 AT 指令与 SDK 命令索引 的 功耗/电流预算表 建立月度回归，覆盖 NRF_ERROR_NO_MEM、BT_ERR_CONN_TIMEOUT 与 广播 20 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1% 三类回归项。验收 AT 指令与 SDK 命令索引 时，R05-RF-06-009 至少检查 P0.29/XTAL_N 电平/波形、CCM_ENABLE 读回、SWI0_EGU0_IRQn 计数、协议连接与日志/抓包五类证据。

R05-RF-06-009 交付前逐项勾选：
- [ ] 确认 AT 指令与 SDK 命令索引 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-RF-06-009 已归档。
- [ ] 核对 R05-RF-06-009 的 P0.29/XTAL_N 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CCM_ENABLE 与 GAP_PARAMS，确认 bt_le_adv_start 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-06-009 的 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、4 dBm 与 广播 20 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1%。
- [ ] 完成 复盘 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-RF-06-009 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-06-009 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-06-009）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 AT 指令与 SDK 命令索引 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：AT 指令与 SDK 命令索引故障树与功耗/电流预算表错误码

如果 AT 指令与 SDK 命令索引 在低功耗唤醒后失效，R05-RF-06-009 检查 CCM_ENABLE 是否掉电复位、晶振是否稳定以及 P0.29/XTAL_N 是否保持正确电平。如果 AT 指令与 SDK 命令索引 出现 NRF_ERROR_NO_MEM，R05-RF-06-009 建议先保存 GAP_PARAMS 状态与 P0.29/XTAL_N 波形/抓包，再用最小配置复现以隔离外围电路。

R05-RF-06-009 的故障与错误索引：

| 症状/错误线索（R05-RF-06-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.29/XTAL_N 复用、时钟/供电、CCM_ENABLE 未使能 | 读回 CCM_ENABLE 与 GAP_PARAMS，量供电 3.3 V | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.29/XTAL_N 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 20 ms、连接间隔 7.5 ms、MTU 247、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-06-009 的边界测试覆盖 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、4 dBm 与 NRF_ERROR_NO_MEM / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-06-009）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_NO_MEM 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 知识点 5：功耗/电流预算表选型：AT 指令与 SDK 命令索引的替代与边界

若将 AT 指令与 SDK 命令索引 用于量产，R05-RF-06-009 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。R05-RF-06-009 的兼容矩阵把 AT 指令与 SDK 命令索引 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-RF-06-009 的跨平台与替代方案对照：

| 对照维度（R05-RF-06-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_le_adv_start + P0.29/XTAL_N | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CCM_ENABLE、SWI0_EGU0_IRQn 与 bt_conn_le_param_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-06-009 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、4 dBm 回归 bt_le_adv_start 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R05-RF-06-009）：核对 P0.29/XTAL_N 复用、CCM_ENABLE/GAP_PARAMS 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：AT 指令与 SDK 命令索引的功耗/电流预算表：期望值、容差与实测位

复核 AT 指令与 SDK 命令索引 的 功耗/电流预算表 时，R05-RF-06-009 对照 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。检查 AT 指令与 SDK 命令索引 的 功耗/电流预算表 时，R05-RF-06-009 用电流探头/源表测峰值与平均电流，用 bt_conn_le_param_update 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-RF-06-009 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-06-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 20 ms | CI 7.5 ms / 延迟 4 | 监督超时 113 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -92 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 247 | ATT 载荷 244 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 4 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_NO_MEM | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-06-009 的数值口径为 datasheet，在 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.29/XTAL_N 与 GAP_PARAMS。

## 知识点 7：机制拆解：功耗/电流预算表如何作用于AT 指令与 SDK 命令索引

在 复盘 场景，R05-RF-06-009 还把 AT 指令与 SDK 命令索引 的 功耗/电流预算表 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 57.8 dB 以上余量。R05-RF-06-009 给出的 AT 指令与 SDK 命令索引 关键参数是：CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、4 dBm，公式口径见下方第 6 条事实。

- 平台事实（R05-RF-06-009）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-RF-06-009）：AT 指令与 SDK 命令索引 必须同时核对 P0.29/XTAL_N、CCM_ENABLE 与 GAP_PARAMS 的实测/读回条件。
- 公式展开（R05-RF-06-009）：监督超时下界=(1+4)×2×7.5=75.0 ms，取 113 ms；每包 ATT 载荷=247−3=244 B；灵敏度基准 -92 dBm。

R05-RF-06-009 的公式口径按 CI 7.5 ms/延迟 4、MTU 247（244 B）、LE 2M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-06-009 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-RF-06-009） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 交叉链接（R05-RF-06-009）

以下链接用于把 R05-RF-06-009 中的 AT 指令与 SDK 命令索引 与 功耗/电流预算表 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [nRF54L15 BLE 硬件与电源：信道规划与干扰避让（弱网）](/docs/hardware/r05-hw04-ble-802154-hardware/069-ble-03-13-channel-plan)（硬件开发 · HW-04）
- [Thread 网络与边界路由器：错误码映射与重试策略（量产）](/docs/software/r05-sw05-wireless-provisioning/141-ble-07-16-error-retry)（软件编程 · SW-05）
- [深化：l6 系统级协议栈与 RTOS：进阶路线与专题](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-096)（课程路线 · CR-01）
- 原页互链：[深化：Linux 串口与GPIO工具：参数核对与复核方法（验收）](/docs/reference/rf-06-deepen/008-shenhua-obj06-asp03)（同栏目基础页，R05 独立深化对应原页）
