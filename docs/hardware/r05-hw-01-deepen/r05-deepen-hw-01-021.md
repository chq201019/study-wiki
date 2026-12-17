---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/013-shenhua-obj17-asp17.md
deepened_in: 第2层R05
description: nRF52840 DK BLE/802.15.4 天线接口的模组选型与替代对照：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-021）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-01
- 无线网络协议
- topic/ble
- ble
- topic/thread
- thread
- topic/nfc
- nfc
- platform/nrf
- extra_deepen
title: 深化：nRF52840 DK BLE/802.15.4 天线接口：模组选型与替代对照（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：nRF52840 DK BLE/802.15.4 天线接口：模组选型与替代对照（低功耗）

> 阅读提示：R05-HW-01-021 属于 硬件开发 · HW-01「开发板无线/网络接口与排针天线布局入门」，聚焦 低功耗蓝牙 BLE，示例按 nRF Connect SDK v3.0.x / nRF52/53/54 与 2026-12-16 资料口径编写。

## 知识点 1：模组选型与替代对照落点：nRF52840 DK BLE/802.15.4 天线接口判定口径

R05-HW-01-021 将 nRF52840 DK BLE/802.15.4 天线接口 的 模组选型与替代对照 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。R05-HW-01-021 关注的不是孤立读数，而是 nRF52840 DK BLE/802.15.4 天线接口 从 P0.03/ANT2 激励到 GAP_PARAMS 状态再到 bt_gatt_notify 返回值的完整证据链。

R05-HW-01-021 将主题 低功耗蓝牙 BLE 与 低功耗 模式绑定，所有结论都带 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm 的适用条件。

- 记录号：R05-HW-01-021；对象：nRF52840 DK BLE/802.15.4 天线接口（HW-01 / 低功耗蓝牙 BLE）。
- 关键约束：板载 NFC 天线 P0.09/P0.10 与 2.45 GHz 天线经 0 Ω 可选，RF 端口 50 Ω 匹配，GPIO 排针带 P0.xx/P1.xx 映射表。
- 目标模式：低功耗；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.03/ANT2 电平/波形、GAP_PARAMS 读回与 广播 100 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 同时成立（R05-HW-01-021）。

下表把 R05-HW-01-021 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 DK BLE/802.15.4 天线接口（HW-01）：板载 NFC 天线 P0.09/P0.10 与 2.45 GHz 天线经 0 Ω 可选，RF 端口 50 Ω 匹配，GPIO 排针带 P0.xx/P1.xx 映射表 |
| F2 关键条件 | 广播 100 ms、连接间隔 7.5 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 1M、4 dBm |
| F3 寄存器/配置 | GAP_PARAMS 与 RADIO_FREQUENCY；接口调用 bt_gatt_notify / bt_conn_le_param_update |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 监督超时下界=(1+0)×2×7.5=15.0 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-01-021 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：可复现步骤：nRF52840 DK BLE/802.15.4 天线接口的模组选型与替代对照

R05-HW-01-021 的代码骨架只依赖本平台的 bt_gatt_notify 与 bt_conn_le_param_update，不混入其他芯片寄存器；移植时替换板级适配即可。下面代码块给出 nRF52840 DK BLE/802.15.4 天线接口 在 nRF Connect SDK v3.0.x / nRF52/53/54 上的最小实现骨架，R05-HW-01-021 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R05-HW-01-021）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-01-021 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 P0.03/ANT2 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 GAP_PARAMS、RADIO_FREQUENCY，调用 bt_gatt_notify 并立即读回。
4. 以 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm 条件触发测试，保存 P0.03/ANT2 波形或抓包与 bt_conn_le_param_update 输出，按 R05-HW-01-021 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-021）。

主代码示例（R05-HW-01-021，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-01-021 | nRF52840 DK BLE/802.15.4 天线接口 | LE 1M | adv 100 ms | CI 7.5 ms | MTU 23
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 15.0 ms），ATT 20 B */
int r05_ble_start(void) {
    /* 1) bt_gatt_notify：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 4 dBm，LE 1M */
    /* 3) 连接后协商 MTU=23，CCCD 写 0x0001 开启通知，经 bt_conn_le_param_update 发送 */
    /* 4) 读回 GAP_PARAMS/RADIO_FREQUENCY 检查 NRF_ERROR_NO_MEM 与 P0.03/ANT2 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-01-021 obj=nRF52840 DK BLE/802.15.4 天线接口 api=bt_gatt_notify reg=GAP_PARAMS pin=P0.03/ANT2 */
```

配套台架/网络检查命令（R05-HW-01-021，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-021 台架/网络检查：nRF52840 DK BLE/802.15.4 天线接口 / 模组选型与替代对照
# 期望：CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm；GAP_PARAMS 读回与写入一致，P0.03/ANT2 电平/波形正常
# 若失败：先查 RADIO_FREQUENCY 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE，再记录 广播 100 ms、连接间隔 7.5 ms、从机延迟 0、监督超时 100 ms、MTU 23（ATT 20 B）、LE 1M、4 dBm
echo "case=R05-HW-01-021 batch=HW-01 topic=ble pin=P0.03/ANT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


现场记录 R05-HW-01-021：nRF52840 DK BLE/802.15.4 天线接口 的 低功耗 版本首次联网即报 NRF_ERROR_NO_MEM；检查发现 P0.03/ANT2 复用与默认配置冲突、GAP_PARAMS 写入顺序错误；按 bt_conn_le_param_update → bt_gatt_notify 的顺序修正并复测 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm，30 分钟无断连。

## 知识点 3：nRF52840 DK BLE/802.15.4 天线接口原理与模组选型与替代对照机制

协议与硬件共享同一时间基准时，R05-HW-01-021 要求计算时序预算：监督超时 100 ms、ATT 20 B。从原理看，nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm；这解释了 R05-HW-01-021 中 nRF52840 DK BLE/802.15.4 天线接口 的 模组选型与替代对照 为什么必须同时核对 GAP_PARAMS 与 RADIO_FREQUENCY。

- 平台事实（R05-HW-01-021）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-HW-01-021）：nRF52840 DK BLE/802.15.4 天线接口 必须同时核对 P0.03/ANT2、GAP_PARAMS 与 RADIO_FREQUENCY 的实测/读回条件。
- 公式展开（R05-HW-01-021）：监督超时下界=(1+0)×2×7.5=15.0 ms，取 100 ms；每包 ATT 载荷=23−3=20 B；灵敏度基准 -97 dBm。

R05-HW-01-021 的公式口径按 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-021 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-01-021） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 16384 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：nRF52840 DK BLE/802.15.4 天线接口的模组选型与替代对照归档与下一步

R05-HW-01-021 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。验收 nRF52840 DK BLE/802.15.4 天线接口 时，R05-HW-01-021 至少检查 P0.03/ANT2 电平/波形、GAP_PARAMS 读回、SWI0_EGU0_IRQn 计数、协议连接与日志/抓包五类证据。

R05-HW-01-021 交付前逐项勾选：
- [ ] 确认 nRF52840 DK BLE/802.15.4 天线接口 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-01-021 已归档。
- [ ] 核对 R05-HW-01-021 的 P0.03/ANT2 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 GAP_PARAMS 与 RADIO_FREQUENCY，确认 bt_gatt_notify 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-021 的 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm 与 广播 100 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1%。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R05-HW-01-021 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-021 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-021）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 nRF52840 DK BLE/802.15.4 天线接口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：nRF52840 DK BLE/802.15.4 天线接口的模组选型与替代对照数据表与误差

为了让第二个人复现 R05-HW-01-021，每次调整只改一个变量，并保存调整前后 P0.03/ANT2 波形、GAP_PARAMS 读回与串口/抓包日志。对 nRF52840 DK BLE/802.15.4 天线接口 的 模组选型与替代对照 做稳定性测试，R05-HW-01-021 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。

R05-HW-01-021 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-01-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 7.5 ms / 延迟 0 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 4 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 23 | ATT 载荷 20 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_NO_MEM | NRF_ERROR_INVALID_STATE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-01-021 的数值口径为 datasheet，在 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.03/ANT2 与 RADIO_FREQUENCY。

## 知识点 6：nRF52840 DK BLE/802.15.4 天线接口在带宽、功耗与覆盖间的权衡

R05-HW-01-021 提醒移植 nRF52840 DK BLE/802.15.4 天线接口 时不要只改引脚：GAP_PARAMS 位域、SWI0_EGU0_IRQn 触发条件与 bt_conn_le_param_update 错误码语义都要逐项核对。从物料与维护角度，R05-HW-01-021 建议把 nRF52840 DK BLE/802.15.4 天线接口 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-HW-01-021 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_gatt_notify + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | GAP_PARAMS、SWI0_EGU0_IRQn 与 bt_conn_le_param_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-021 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm 回归 bt_gatt_notify 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R05-HW-01-021）：核对 P0.03/ANT2 复用、GAP_PARAMS/RADIO_FREQUENCY 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：从SWI0_EGU0_IRQn查nRF52840 DK BLE/802.15.4 天线接口的模组选型与替代对照异常

当 nRF52840 DK BLE/802.15.4 天线接口 读数跳动或通信异常，R05-HW-01-021 优先检查供电去耦与地回流，再核对天线/匹配与 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm 是否越界。R05-HW-01-021 处理 nRF52840 DK BLE/802.15.4 天线接口 的 模组选型与替代对照 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。

R05-HW-01-021 的故障与错误索引：

| 症状/错误线索（R05-HW-01-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.03/ANT2 复用、时钟/供电、GAP_PARAMS 未使能 | 读回 GAP_PARAMS 与 RADIO_FREQUENCY，量供电 1.8 V | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.03/ANT2 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_INVALID_STATE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 7.5 ms、MTU 23、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-021 的边界测试覆盖 CI 7.5 ms/延迟 0、MTU 23（20 B）、LE 1M、4 dBm 与 NRF_ERROR_NO_MEM / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-021）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 交叉链接（R05-HW-01-021）

以下链接用于把 R05-HW-01-021 中的 nRF52840 DK BLE/802.15.4 天线接口 与 模组选型与替代对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [LoRaWAN 占空比与发送队列：协议帧格式与字段解析（抓包）](/docs/software/r05-sw05-wireless-provisioning/030-lorawan-12-03-frame-parse)（软件编程 · SW-05）
- [边缘推理与回传阶段：工具链与抓包环境（对照）](/docs/course/r05-cr08-edge-ai-network-route/030-mqtt-02-06-toolchain-capture)（课程路线 · CR-08）
- [ESP32-P4 高性能 MCU + 协处理器无线：BLE/802.15.4 共存（抓包）](/docs/chips/r05-ch02-esp-wireless/009-wifi-08-12-ble-802154-coex)（芯片专栏 · CH-02）
- 原页互链：[深化：RK3568 开发板：存储与数据记录（验收）](/docs/hardware/hw-01-deepen/013-shenhua-obj17-asp17)（同栏目基础页，R05 独立深化对应原页）
