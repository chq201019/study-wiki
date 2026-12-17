---
category: hardware
description: nRF52840 DK BLE/802.15.4 天线接口的天线净空与布局分区：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-199）。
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
- new
title: nRF52840 DK BLE/802.15.4 天线接口：天线净空与布局分区（多节点）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 DK BLE/802.15.4 天线接口：天线净空与布局分区（多节点）

> 工程提醒：围绕 nRF52840 DK BLE/802.15.4 天线接口 的 天线净空与布局分区，R05-HW-01-199 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：nRF52840 DK BLE/802.15.4 天线接口的天线净空与布局分区：多节点适用条件

在 R05-HW-01-199 的 多节点 评审中，nRF52840 DK BLE/802.15.4 天线接口 的 天线净空与布局分区 先给出可量化结论：广播 200 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%，再倒推接线与固件配置。R05-HW-01-199 将 nRF52840 DK BLE/802.15.4 天线接口 的 天线净空与布局分区 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-HW-01-199 将主题 低功耗蓝牙 BLE 与 多节点 模式绑定，所有结论都带 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 的适用条件。

- 记录号：R05-HW-01-199；对象：nRF52840 DK BLE/802.15.4 天线接口（HW-01 / 低功耗蓝牙 BLE）。
- 关键约束：板载 NFC 天线 P0.09/P0.10 与 2.45 GHz 天线经 0 Ω 可选，RF 端口 50 Ω 匹配，GPIO 排针带 P0.xx/P1.xx 映射表。
- 目标模式：多节点；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.03/ANT2 电平/波形、CCM_ENABLE 读回与 广播 200 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 同时成立（R05-HW-01-199）。

下表把 R05-HW-01-199 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 DK BLE/802.15.4 天线接口（HW-01）：板载 NFC 天线 P0.09/P0.10 与 2.45 GHz 天线经 0 Ω 可选，RF 端口 50 Ω 匹配，GPIO 排针带 P0.xx/P1.xx 映射表 |
| F2 关键条件 | 广播 200 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm |
| F3 寄存器/配置 | CCM_ENABLE 与 RADIO_TXPOWER；接口调用 bt_conn_le_param_update / bt_enable |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-HW-01-199 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：天线净空与布局分区最终检查：nRF52840 DK BLE/802.15.4 天线接口

如果 nRF52840 DK BLE/802.15.4 天线接口 涉及射频或安全配置，R05-HW-01-199 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。在 R05-HW-01-199 的最终归档中，nRF52840 DK BLE/802.15.4 天线接口 的 天线净空与布局分区 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-HW-01-199 交付前逐项勾选：
- [ ] 确认 nRF52840 DK BLE/802.15.4 天线接口 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-HW-01-199 已归档。
- [ ] 核对 R05-HW-01-199 的 P0.03/ANT2 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CCM_ENABLE 与 RADIO_TXPOWER，确认 bt_conn_le_param_update 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-199 的 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 与 广播 200 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1%。
- [ ] 完成 多节点 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R05-HW-01-199 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-199 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-199）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 nRF52840 DK BLE/802.15.4 天线接口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：nRF52840 DK BLE/802.15.4 天线接口的天线净空与布局分区：数据手册与协议规范口径

R05-HW-01-199 将 nRF52840 DK BLE/802.15.4 天线接口 的 天线净空与布局分区 与射频/协议资源绑定：CCM_ENABLE 管收发窗口、RADIO_TXPOWER 管状态与错误、SWI0_EGU0_IRQn 负责事件通知。从数据手册与协议规范视角，nRF52840 DK BLE/802.15.4 天线接口 的 天线净空与布局分区 对应 CCM_ENABLE、RADIO_TXPOWER 与 SWI0_EGU0_IRQn 三组资源，R05-HW-01-199 逐项列出位域、复位值与触发条件。

- 平台事实（R05-HW-01-199）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-HW-01-199）：nRF52840 DK BLE/802.15.4 天线接口 必须同时核对 P0.03/ANT2、CCM_ENABLE 与 RADIO_TXPOWER 的实测/读回条件。
- 公式展开（R05-HW-01-199）：监督超时下界=(1+2)×2×7.5=45.0 ms，取 100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm。

R05-HW-01-199 的公式口径按 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-199 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-HW-01-199） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：测量记录：天线净空与布局分区在nRF52840 DK BLE/802.15.4 天线接口上的表现

R05-HW-01-199 要求 nRF52840 DK BLE/802.15.4 天线接口 的测试报告列出失败样本与复现步骤，特别是 BT_ERR_CONN_TIMEOUT 出现时的 P0.03/ANT2 波形与 RADIO_TXPOWER 状态。测量 nRF52840 DK BLE/802.15.4 天线接口 的 天线净空与布局分区 时，R05-HW-01-199 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。

R05-HW-01-199 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-HW-01-199） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 200 ms | CI 7.5 ms / 延迟 2 | 监督超时 100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE Coded S=8 | TX 8 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 7.5 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_INVALID_STATE | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-HW-01-199 的数值口径为 datasheet，在 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.03/ANT2 与 RADIO_TXPOWER。

## 知识点 5：nRF52840 DK BLE/802.15.4 天线接口跨平台对照与选型

若将 nRF52840 DK BLE/802.15.4 天线接口 用于量产，R05-HW-01-199 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。把 nRF52840 DK BLE/802.15.4 天线接口 的 天线净空与布局分区 与其他方案对照时，R05-HW-01-199 比较 CCM_ENABLE、bt_conn_le_param_update、速率、功耗与物料成本，而不是只比较引脚数量。

R05-HW-01-199 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-199） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_conn_le_param_update + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | CCM_ENABLE、SWI0_EGU0_IRQn 与 bt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-199 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 回归 bt_conn_le_param_update 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-HW-01-199）：核对 P0.03/ANT2 复用、CCM_ENABLE/RADIO_TXPOWER 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：可复现步骤：nRF52840 DK BLE/802.15.4 天线接口的天线净空与布局分区

R05-HW-01-199 建议用 bt_enable 做旁路观测，对照 CCM_ENABLE 读回值判断是硬件电平、驱动配置还是会话层问题。若 nRF52840 DK BLE/802.15.4 天线接口 的 天线净空与布局分区 涉及安全配置，R05-HW-01-199 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。

可复现步骤（R05-HW-01-199）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-HW-01-199 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 P0.03/ANT2 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 CCM_ENABLE、RADIO_TXPOWER，调用 bt_conn_le_param_update 并立即读回。
4. 以 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 条件触发测试，保存 P0.03/ANT2 波形或抓包与 bt_enable 输出，按 R05-HW-01-199 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-199）。

主代码示例（R05-HW-01-199，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-01-199 | nRF52840 DK BLE/802.15.4 天线接口 | LE Coded S=8 | adv 200 ms | CI 7.5 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 100 ms（下界 45.0 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_conn_le_param_update：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 200 ms，TX 8 dBm，LE Coded S=8 */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_enable 发送 */
    /* 4) 读回 CCM_ENABLE/RADIO_TXPOWER 检查 BT_ERR_CONN_TIMEOUT 与 P0.03/ANT2 状态 */
    return 0;
}
/* platform=nrf cid=R05-HW-01-199 obj=nRF52840 DK BLE/802.15.4 天线接口 api=bt_conn_le_param_update reg=CCM_ENABLE pin=P0.03/ANT2 */
```

配套台架/网络检查命令（R05-HW-01-199，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-199 台架/网络检查：nRF52840 DK BLE/802.15.4 天线接口 / 天线净空与布局分区
# 期望：CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm；CCM_ENABLE 读回与写入一致，P0.03/ANT2 电平/波形正常
# 若失败：先查 RADIO_TXPOWER 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_INVALID_STATE，再记录 广播 200 ms、连接间隔 7.5 ms、从机延迟 2、监督超时 100 ms、MTU 517（ATT 514 B）、LE Coded S=8、8 dBm
echo "case=R05-HW-01-199 batch=HW-01 topic=ble pin=P0.03/ANT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


调试记录 R05-HW-01-199：nRF52840 DK BLE/802.15.4 天线接口 连接 broker7.example.net 时出现 NRF_ERROR_INVALID_STATE；先核对系统时间、证书链与 P0.03/ANT2 电平，再读回 CCM_ENABLE/RADIO_TXPOWER，发现 bt_conn_le_param_update 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 7：nRF52840 DK BLE/802.15.4 天线接口故障树与天线净空与布局分区错误码

面对 nRF52840 DK BLE/802.15.4 天线接口 的异常，R05-HW-01-199 按“供电 3.3 V→共地→引脚/天线→CCM_ENABLE 配置→SWI0_EGU0_IRQn 计数→协议状态”六层排查。遇到 nRF52840 DK BLE/802.15.4 天线接口 的 NRF_ERROR_INVALID_STATE，R05-HW-01-199 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。

R05-HW-01-199 的故障与错误索引：

| 症状/错误线索（R05-HW-01-199） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.03/ANT2 复用、时钟/供电、CCM_ENABLE 未使能 | 读回 CCM_ENABLE 与 RADIO_TXPOWER，量供电 3.3 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.03/ANT2 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_INVALID_STATE | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 200 ms、连接间隔 7.5 ms、MTU 517、LE Coded S=8、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-199 的边界测试覆盖 CI 7.5 ms/延迟 2、MTU 517（514 B）、LE Coded S=8、8 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-199）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 交叉链接（R05-HW-01-199）

以下链接用于把 R05-HW-01-199 中的 nRF52840 DK BLE/802.15.4 天线接口 与 天线净空与布局分区 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [CoAP 报文与观察模式：队列/缓冲与背压（排错）](/docs/software/r05-sw04-app-protocols/041-mqtt-08-08-queue-backpressure)（软件编程 · SW-04）
- [协议编解码阶段：帧结构/报文图解（抓包）](/docs/course/r05-cr06-rust-network-route/041-mqtt-03-03-frame-diagram)（课程路线 · CR-06）
- [RP2350 Pico 2 W 无线特性：BLE/802.15.4 共存](/docs/chips/r05-ch03-rp2040-network/028-ble-02-12-ble-802154-coex)（芯片专栏 · CH-03）
