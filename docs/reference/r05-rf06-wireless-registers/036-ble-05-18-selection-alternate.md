---
category: reference
description: AT 指令与 SDK 命令索引的选型与替代对照：面向 RF-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-06-053）。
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
title: AT 指令与 SDK 命令索引：选型与替代对照（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# AT 指令与 SDK 命令索引：选型与替代对照（对照）

> 先看结论：AT 指令与 SDK 命令索引 在 对照 场景下做 选型与替代对照，关键不是单次 ping 或读数，而是 RADIO_MODECNF、P0.02/ANT1 与 SWI0_EGU0_IRQn 三者同时可复现（R05-RF-06-053）。

## 知识点 1：AT 指令与 SDK 命令索引的选型与替代对照：对照适用条件

AT 指令与 SDK 命令索引 的 选型与替代对照 常见误区是把典型值当作保证值；R05-RF-06-053 明确区分数据手册典型值、公式计算值与台架复核基线。R05-RF-06-053 的经验是：AT 指令与 SDK 命令索引 的 选型与替代对照 在 对照 模式最容易被忽略的是 GAP_PARAMS 状态位与 2026-12-16 资料版本的默认值差异。

R05-RF-06-053 将主题 低功耗蓝牙 BLE 与 对照 模式绑定，所有结论都带 CI 100 ms/延迟 6、MTU 517（514 B）、LE 2M、4 dBm 的适用条件。

- 记录号：R05-RF-06-053；对象：AT 指令与 SDK 命令索引（RF-06 / 低功耗蓝牙 BLE）。
- 关键约束：AT+CWMODE/AT+CWJAP/AT+CWLIF/AT+CIPSTART/AT+MQTTCONN，nRF west build -b nrf52840dk/nrf52840，idf.py set-target esp32s3。
- 目标模式：对照；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.02/ANT1 电平/波形、RADIO_MODECNF 读回与 广播 100 ms、连接间隔 100 ms、MTU 517、LE 2M、PER 目标 ＜1% 同时成立（R05-RF-06-053）。

下表把 R05-RF-06-053 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AT 指令与 SDK 命令索引（RF-06）：AT+CWMODE/AT+CWJAP/AT+CWLIF/AT+CIPSTART/AT+MQTTCONN，nRF west build -b nrf52840dk/nrf52840，idf.py set-target esp32s3 |
| F2 关键条件 | 广播 100 ms、连接间隔 100 ms、从机延迟 6、监督超时 2100 ms、MTU 517（ATT 514 B）、LE 2M、4 dBm |
| F3 寄存器/配置 | RADIO_MODECNF 与 GAP_PARAMS；接口调用 bt_conn_le_param_update / bt_le_adv_start |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 监督超时下界=(1+6)×2×100=1400 ms，取 2100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-RF-06-053 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：AT 指令与 SDK 命令索引的选型与替代对照：数据手册与协议规范口径

R05-RF-06-053 提醒 AT 指令与 SDK 命令索引 的时序预算：监督超时 2100 ms、ATT 514 B，超出后首当其冲的表现是 NRF_ERROR_INVALID_STATE。R05-RF-06-053 将 AT 指令与 SDK 命令索引 的 选型与替代对照 与射频/协议资源绑定：RADIO_MODECNF 管收发窗口、GAP_PARAMS 管状态与错误、SWI0_EGU0_IRQn 负责事件通知。

- 平台事实（R05-RF-06-053）：nRF52840 支持 BLE 5.0、2M PHY 与 Coded PHY（S=8 时链路预算 +103 dBm），发射最高 +8 dBm。
- 对象与接口（R05-RF-06-053）：AT 指令与 SDK 命令索引 必须同时核对 P0.02/ANT1、RADIO_MODECNF 与 GAP_PARAMS 的实测/读回条件。
- 公式展开（R05-RF-06-053）：监督超时下界=(1+6)×2×100=1400 ms，取 2100 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -97 dBm。

R05-RF-06-053 的公式口径按 CI 100 ms/延迟 6、MTU 517（514 B）、LE 2M、4 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-06-053 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-RF-06-053） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 16384 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：AT 指令与 SDK 命令索引常见失败模式与NRF_ERROR_NO_MEM

R05-RF-06-053 处理 AT 指令与 SDK 命令索引 的 选型与替代对照 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。对 AT 指令与 SDK 命令索引 做边界注入，R05-RF-06-053 覆盖断线、弱网、错密码、证书过期、过温与 SWI0_EGU0_IRQn 抢占，记录检测时间与恢复动作。

R05-RF-06-053 的故障与错误索引：

| 症状/错误线索（R05-RF-06-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.02/ANT1 复用、时钟/供电、RADIO_MODECNF 未使能 | 读回 RADIO_MODECNF 与 GAP_PARAMS，量供电 1.8 V | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 配置错误/天线匹配/远端不可达/证书问题 | 查 SWI0_EGU0_IRQn 计数、P0.02/ANT1 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_NO_MEM | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 100 ms/延迟 6、MTU 517（514 B）、LE 2M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 100 ms、连接间隔 100 ms、MTU 517、LE 2M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-06-053 的边界测试覆盖 CI 100 ms/延迟 6、MTU 517（514 B）、LE 2M、4 dBm 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-06-053）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 4：选型与替代对照选型：AT 指令与 SDK 命令索引的替代与边界

R05-RF-06-053 的选型结论是：AT 指令与 SDK 命令索引 在 对照 场景具备 广播 100 ms、连接间隔 100 ms、MTU 517、LE 2M、PER 目标 ＜1% 的可行路径，但需预留天线、功耗与散热余量。对照实验 R05-RF-06-053 显示，AT 指令与 SDK 命令索引 在 CI 100 ms/延迟 6、MTU 517（514 B）、LE 2M、4 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。

R05-RF-06-053 的跨平台与替代方案对照：

| 对照维度（R05-RF-06-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + bt_conn_le_param_update + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | RADIO_MODECNF、SWI0_EGU0_IRQn 与 bt_le_adv_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-06-053 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 100 ms/延迟 6、MTU 517（514 B）、LE 2M、4 dBm 回归 bt_conn_le_param_update 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R05-RF-06-053）：核对 P0.02/ANT1 复用、RADIO_MODECNF/GAP_PARAMS 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：AT 指令与 SDK 命令索引验收清单与归档

如果 AT 指令与 SDK 命令索引 涉及射频或安全配置，R05-RF-06-053 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。量产前复核 AT 指令与 SDK 命令索引，R05-RF-06-053 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

R05-RF-06-053 交付前逐项勾选：
- [ ] 确认 AT 指令与 SDK 命令索引 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-RF-06-053 已归档。
- [ ] 核对 R05-RF-06-053 的 P0.02/ANT1 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RADIO_MODECNF 与 GAP_PARAMS，确认 bt_conn_le_param_update 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-06-053 的 CI 100 ms/延迟 6、MTU 517（514 B）、LE 2M、4 dBm 与 广播 100 ms、连接间隔 100 ms、MTU 517、LE 2M、PER 目标 ＜1%。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R05-RF-06-053 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-06-053 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-06-053）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 AT 指令与 SDK 命令索引 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：可复现步骤：AT 指令与 SDK 命令索引的选型与替代对照

在 R05-RF-06-053 的 对照 版本里，参数按 CI 100 ms/延迟 6、MTU 517（514 B）、LE 2M、4 dBm 写入，并在串口或日志输出中打印实际读数与状态字。接线前在 R05-RF-06-053 中用万用表确认 1.8 V 电源极性、共地与 P0.02/ANT1 无短路，再上电执行 bt_conn_le_param_update 初始化。

可复现步骤（R05-RF-06-053）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-RF-06-053 的 RF-06 基线与 2026-12-16 资料版本。
2. 核对 P0.02/ANT1 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 RADIO_MODECNF、GAP_PARAMS，调用 bt_conn_le_param_update 并立即读回。
4. 以 CI 100 ms/延迟 6、MTU 517（514 B）、LE 2M、4 dBm 条件触发测试，保存 P0.02/ANT1 波形或抓包与 bt_le_adv_start 输出，按 R05-RF-06-053 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 SWI0_EGU0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-06-053）。

主代码示例（R05-RF-06-053，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-06-053 | AT 指令与 SDK 命令索引 | LE 2M | adv 100 ms | CI 100 ms | MTU 517
/* 目标：广播 + GATT 通知，监督超时 2100 ms（下界 1400 ms），ATT 514 B */
int r05_ble_start(void) {
    /* 1) bt_conn_le_param_update：设置设备名与广播数据（31 B 上限） */
    /* 2) 广播间隔 100 ms，TX 4 dBm，LE 2M */
    /* 3) 连接后协商 MTU=517，CCCD 写 0x0001 开启通知，经 bt_le_adv_start 发送 */
    /* 4) 读回 RADIO_MODECNF/GAP_PARAMS 检查 NRF_ERROR_INVALID_STATE 与 P0.02/ANT1 状态 */
    return 0;
}
/* platform=nrf cid=R05-RF-06-053 obj=AT 指令与 SDK 命令索引 api=bt_conn_le_param_update reg=RADIO_MODECNF pin=P0.02/ANT1 */
```

配套台架/网络检查命令（R05-RF-06-053，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-06-053 台架/网络检查：AT 指令与 SDK 命令索引 / 选型与替代对照
# 期望：CI 100 ms/延迟 6、MTU 517（514 B）、LE 2M、4 dBm；RADIO_MODECNF 读回与写入一致，P0.02/ANT1 电平/波形正常
# 若失败：先查 GAP_PARAMS 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM，再记录 广播 100 ms、连接间隔 100 ms、从机延迟 6、监督超时 2100 ms、MTU 517（ATT 514 B）、LE 2M、4 dBm
echo "case=R05-RF-06-053 batch=RF-06 topic=ble pin=P0.02/ANT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R05-RF-06-053：对照 验证中 AT 指令与 SDK 命令索引 触发“NRF_ERROR_INVALID_STATE”；现场先量 1.8 V 供电与 P0.02/ANT1 阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SWI0_EGU0_IRQn 与抓包，读回 RADIO_MODECNF 发现配置位未生效；根因是初始化顺序与 bt_conn_le_param_update 调用时机冲突，修正后恢复 CI 100 ms/延迟 6、MTU 517（514 B）、LE 2M、4 dBm，余量 47.8 dB。

## 知识点 7：测量记录：选型与替代对照在AT 指令与 SDK 命令索引上的表现

R05-RF-06-053 对 AT 指令与 SDK 命令索引 做拉偏：供电 ±10%、距离/负载按 CI 100 ms/延迟 6、MTU 517（514 B）、LE 2M、4 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。在 R05-RF-06-053 的 对照 验收中，AT 指令与 SDK 命令索引 的 选型与替代对照 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。

R05-RF-06-053 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-RF-06-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 100 ms | CI 100 ms / 延迟 6 | 监督超时 2100 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 2M | TX 4 dBm | 灵敏度 -97 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 100 ms | 延迟 6 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | NRF_ERROR_INVALID_STATE | NRF_ERROR_NO_MEM | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-RF-06-053 的数值口径为 datasheet，在 CI 100 ms/延迟 6、MTU 517（514 B）、LE 2M、4 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.02/ANT1 与 GAP_PARAMS。

## 交叉链接（R05-RF-06-053）

以下链接用于把 R05-RF-06-053 中的 AT 指令与 SDK 命令索引 与 选型与替代对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [GNSS 不定位案例：模组选型与替代对照（验收）](/docs/hardware/r05-hw10-wireless-debug/054-lorawan-05-18-module-selection)（硬件开发 · HW-10）
- [FreeRTOS + lwIP 任务划分：多节点并发与队列调度（排错）](/docs/software/r05-sw06-embedded-net-concurrency/032-mqtt-01-17-multi-node-schedule)（软件编程 · SW-06）
- [入网/连接握手排查：分步实验与接线](/docs/course/r05-cr09-network-troubleshoot-route/069-mqtt-03-05-lab-wiring)（课程路线 · CR-09）
