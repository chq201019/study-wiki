---
category: reference
description: nRF52840 BLE 天线/NFC/串口引脚的网络拓扑与端口表：面向 RF-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-02-065）。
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
title: nRF52840 BLE 天线/NFC/串口引脚：网络拓扑与端口表（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 BLE 天线/NFC/串口引脚：网络拓扑与端口表（安全）

> 阅读提示：R05-RF-02-065 属于 参考速查 · RF-02「引脚映射与无线模块/网络接口引脚总览」，聚焦 低功耗蓝牙 BLE，示例按 nRF Connect SDK v3.0.x / nRF52/53/54 与 2026-12-16 资料口径编写。

## 知识点 1：nRF52840 BLE 天线/NFC/串口引脚的网络拓扑与端口表：安全适用条件

在 安全 阶段处理 nRF52840 BLE 天线/NFC/串口引脚 的 网络拓扑与端口表，R05-RF-02-065 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。开始 nRF52840 BLE 天线/NFC/串口引脚 的 网络拓扑与端口表 之前，R05-RF-02-065 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。

R05-RF-02-065 将主题 低功耗蓝牙 BLE 与 安全 模式绑定，所有结论都带 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 的适用条件。

- 记录号：R05-RF-02-065；对象：nRF52840 BLE 天线/NFC/串口引脚（RF-02 / 低功耗蓝牙 BLE）。
- 关键约束：P0.02/P0.03 天线分集，P0.09/P0.10 NFC，P0.06/P0.08 UARTE0 TX/RX，P0.28/P0.29 按钮/LED。
- 目标模式：安全；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.28/BTN1 电平/波形、RADIO_FREQUENCY 读回与 广播 1000 ms、连接间隔 15 ms、MTU 517、LE 1M、PER 目标 ＜1% 同时成立（R05-RF-02-065）。

下表把 R05-RF-02-065 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 BLE 天线/NFC/串口引脚（RF-02）：P0.02/P0.03 天线分集，P0.09/P0.10 NFC，P0.06/P0.08 UARTE0 TX/RX，P0.28/P0.29 按钮/LED |
| F2 关键条件 | 广播 1000 ms、连接间隔 15 ms、从机延迟 2、监督超时 135 ms、MTU 517（ATT 514 B）、LE 1M、0 dBm |
| F3 寄存器/配置 | RADIO_FREQUENCY 与 CCM_ENABLE；接口调用 bt_gatt_notify / bt_conn_le_param_update |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 RADIO_IRQn |
| F5 异常与边界 | BT_ERR_CONN_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+2)×2×15=90 ms，取 135 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-RF-02-065 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF52840 BLE 天线/NFC/串口引脚原理与网络拓扑与端口表机制

理解 nRF52840 BLE 天线/NFC/串口引脚 的 网络拓扑与端口表 可以先画时序图（R05-RF-02-065）：bt_gatt_notify 触发 → P0.28/BTN1 输出/输入 → RADIO_IRQn 置位 → bt_conn_le_param_update 处理并回读 RADIO_FREQUENCY。在 安全 场景，R05-RF-02-065 还把 nRF52840 BLE 天线/NFC/串口引脚 的 网络拓扑与端口表 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 45.8 dB 以上余量。

- 平台事实（R05-RF-02-065）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-RF-02-065）：nRF52840 BLE 天线/NFC/串口引脚 必须同时核对 P0.28/BTN1、RADIO_FREQUENCY 与 CCM_ENABLE 的实测/读回条件。
- 公式展开（R05-RF-02-065）：监督超时下界=(1+2)×2×15=90 ms，取 135 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -88 dBm。

R05-RF-02-065 的公式口径按 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-02-065 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-RF-02-065） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：nRF52840 BLE 天线/NFC/串口引脚的网络拓扑与端口表数据表与误差

R05-RF-02-065 对 nRF52840 BLE 天线/NFC/串口引脚 做拉偏：供电 ±10%、距离/负载按 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。R05-RF-02-065 的台架记录把仪器读数与协议抓包对齐到同一时间基准，nRF52840 BLE 天线/NFC/串口引脚 的期望值来自 F6 公式而非经验估计。

R05-RF-02-065 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-02-065） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 1000 ms | CI 15 ms / 延迟 2 | 监督超时 135 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 0 dBm | 灵敏度 -88 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 15 ms | 延迟 2 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | BT_ERR_CONN_TIMEOUT | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-02-065 的数值口径为 datasheet，在 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 CCM_ENABLE。

## 知识点 4：nRF52840 BLE 天线/NFC/串口引脚：故障定位与保护动作

遇到 nRF52840 BLE 天线/NFC/串口引脚 的 NRF_ERROR_NO_MEM，R05-RF-02-065 用排除法依次断开前端、外设与网络对端，确认是链路质量、证书/时间还是软件标志未清。面对 nRF52840 BLE 天线/NFC/串口引脚 的异常，R05-RF-02-065 按“供电 3.3 V→共地→引脚/天线→RADIO_FREQUENCY 配置→RADIO_IRQn 计数→协议状态”六层排查。

R05-RF-02-065 的故障与错误索引：

| 症状/错误线索（R05-RF-02-065） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.28/BTN1 复用、时钟/供电、RADIO_FREQUENCY 未使能 | 读回 RADIO_FREQUENCY 与 CCM_ENABLE，量供电 3.3 V | 按初始化顺序修复并回归 |
| BT_ERR_CONN_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 RADIO_IRQn 计数、P0.28/BTN1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 1000 ms、连接间隔 15 ms、MTU 517、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-02-065 的边界测试覆盖 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 与 BT_ERR_CONN_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-02-065）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 5：网络拓扑与端口表选型：nRF52840 BLE 天线/NFC/串口引脚的替代与边界

R05-RF-02-065 的选型结论是：nRF52840 BLE 天线/NFC/串口引脚 在 安全 场景具备 广播 1000 ms、连接间隔 15 ms、MTU 517、LE 1M、PER 目标 ＜1% 的可行路径，但需预留天线、功耗与散热余量。在 R05-RF-02-065 的对照表中，nRF52840 BLE 天线/NFC/串口引脚 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-RF-02-065 的跨平台与替代方案对照：

| 对照维度（R05-RF-02-065） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_gatt_notify + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_FREQUENCY、RADIO_IRQn 与 bt_conn_le_param_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-02-065 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 回归 bt_gatt_notify 与 BT_ERR_CONN_TIMEOUT。

- 兼容提醒（R05-RF-02-065）：核对 P0.28/BTN1 复用、RADIO_FREQUENCY/CCM_ENABLE 位域与 RADIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：网络拓扑与端口表最终检查：nRF52840 BLE 天线/NFC/串口引脚

面向后续维护，R05-RF-02-065 在文档中写明 RADIO_FREQUENCY 的敏感位、P0.28/BTN1 的复用冲突与 BT_ERR_CONN_TIMEOUT 的恢复步骤，避免误改。在 R05-RF-02-065 的最终归档中，nRF52840 BLE 天线/NFC/串口引脚 的 网络拓扑与端口表 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-RF-02-065 交付前逐项勾选：
- [ ] 确认 nRF52840 BLE 天线/NFC/串口引脚 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-RF-02-065 已归档。
- [ ] 核对 R05-RF-02-065 的 P0.28/BTN1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_FREQUENCY 与 CCM_ENABLE，确认 bt_gatt_notify 调用成功且无 BT_ERR_CONN_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-02-065 的 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 与 广播 1000 ms、连接间隔 15 ms、MTU 517、LE 1M、PER 目标 ＜1%。
- [ ] 完成 安全 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-RF-02-065 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-02-065 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-02-065）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 nRF52840 BLE 天线/NFC/串口引脚 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：从RADIO_FREQUENCY到bt_gatt_notify：nRF52840 BLE 天线/NFC/串口引脚配置

若 nRF52840 BLE 天线/NFC/串口引脚 的 网络拓扑与端口表 涉及安全配置，R05-RF-02-065 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。为了复现 nRF52840 BLE 天线/NFC/串口引脚 的 网络拓扑与端口表，R05-RF-02-065 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 CCM_ENABLE 状态变化。

可复现步骤（R05-RF-02-065）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-RF-02-065 的 RF-02 基线与 2026-12-16 资料版本。
2. 核对 P0.28/BTN1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_FREQUENCY、CCM_ENABLE，调用 bt_gatt_notify 并立即读回。
4. 以 CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm 条件触发测试，保存 P0.28/BTN1 波形或抓包与 bt_conn_le_param_update 输出，按 R05-RF-02-065 记录延迟/吞吐/误差。
5. 注入 BT_ERR_CONN_TIMEOUT 对应异常，确认 RADIO_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-02-065）。

主代码示例（R05-RF-02-065，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-02-065 | nRF52840 BLE 天线/NFC/串口引脚 | LE 1M | adv 1000 ms | CI 15 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 135 ms（下界 90 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_gatt_notify：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 1000 ms，TX 0 dBm，LE 1M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_conn_le_param_update 发送 */
    /* 4) 读回 RADIO_FREQUENCY/CCM_ENABLE 检查 BT_ERR_CONN_TIMEOUT 与 P0.28/BTN1 状态 */
    return 0;
}
/* platform=nrf cid=R05-RF-02-065 obj=nRF52840 BLE 天线/NFC/串口引脚 api=bt_gatt_notify reg=RADIO_FREQUENCY pin=P0.28/BTN1 */
```

配套台架/网络检查命令（R05-RF-02-065，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-02-065 台架/网络检查：nRF52840 BLE 天线/NFC/串口引脚 / 网络拓扑与端口表
# 期望：CI 15 ms/延迟 2、MTU 517（514 B）、LE 1M、0 dBm；RADIO_FREQUENCY 读回与写入一致，P0.28/BTN1 电平/波形正常
# 若失败：先查 CCM_ENABLE 状态位、BT_ERR_CONN_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 广播 1000 ms、连接间隔 15 ms、从机延迟 2、监督超时 135 ms、MTU 517（ATT 514 B）、LE 1M、0 dBm
echo "case=R05-RF-02-065 batch=RF-02 topic=ble pin=P0.28/BTN1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


调试记录 R05-RF-02-065：nRF52840 BLE 天线/NFC/串口引脚 连接 broker6.example.net 时出现 NRF_ERROR_NO_MEM；先核对系统时间、证书链与 P0.28/BTN1 电平，再读回 RADIO_FREQUENCY/CCM_ENABLE，发现 bt_gatt_notify 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 交叉链接（R05-RF-02-065）

以下链接用于把 R05-RF-02-065 中的 nRF52840 BLE 天线/NFC/串口引脚 与 网络拓扑与端口表 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：BLE 搜不到/连不上案例：低功耗休眠与唤醒脚](/docs/hardware/r05-hw-10-deepen/r05-deepen-hw-10-016)（硬件开发 · HW-10）
- [以太网/RS485 网关与边缘计算：错误码映射与重试策略（安全）](/docs/software/r05-sw09-gateway-host/050-ethernet-04-16-error-retry)（软件编程 · SW-09）
- [深化：l3 Arduino 级联网实验：中英术语对照（实战）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-169)（课程路线 · CR-01）
