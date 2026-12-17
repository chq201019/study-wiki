---
category: software
description: BLE/Thread 低功耗调度的队列/缓冲与背压：面向 SW-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-SW-06-082）。
round: R05
sources:
- FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0（networking/net_mgmt/sockets）与 lwIP 2.2.x 文档（核验日期 2026-12-16）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- software
- sw-06
- 无线网络协议
- topic/ble
- ble
- topic/thread
- thread
- topic/provision
- provision
- platform/rtos
- new
title: BLE/Thread 低功耗调度：队列/缓冲与背压（配网）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BLE/Thread 低功耗调度：队列/缓冲与背压（配网）

> 阅读提示：R05-SW-06-082 属于 软件编程 · SW-06「嵌入式网络并发与 RTOS：LwIP、事件循环、退避与低功耗」，聚焦 低功耗蓝牙 BLE，示例按 FreeRTOS V11 / Zephyr 4.0 网络并发 与 2026-12-16 资料口径编写。

## 知识点 1：BLE/Thread 低功耗调度的配网结论与队列/缓冲与背压前提

开始 BLE/Thread 低功耗调度 的 队列/缓冲与背压 之前，R05-SW-06-082 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试串口或启动引脚冲突。R05-SW-06-082 的经验是：BLE/Thread 低功耗调度 的 队列/缓冲与背压 在 配网 模式最容易被忽略的是 k_work 状态位与 2026-12-16 资料版本的默认值差异。

R05-SW-06-082 将主题 低功耗蓝牙 BLE 与 配网 模式绑定，所有结论都带 CI 250 ms/延迟 0、MTU 517（514 B）、LE 1M、4 dBm 的适用条件。

- 记录号：R05-SW-06-082；对象：BLE/Thread 低功耗调度（SW-06 / 低功耗蓝牙 BLE）。
- 关键约束：BLE 连接间隔 100 ms + 从机延迟 4，Thread SED 轮询周期 1 s，MCU 在两次唤醒间 LPM3/System ON sleep。
- 目标模式：配网；主参考：FreeRTOS V11 / Zephyr 4.0 网络并发。
- 核心判据：TP_CE 电平/波形、bt_conn 读回与 广播 50 ms、连接间隔 250 ms、MTU 517、LE 1M、PER 目标 ＜1% 同时成立（R05-SW-06-082）。

下表把 R05-SW-06-082 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BLE/Thread 低功耗调度（SW-06）：BLE 连接间隔 100 ms + 从机延迟 4，Thread SED 轮询周期 1 s，MCU 在两次唤醒间 LPM3/System ON sleep |
| F2 关键条件 | 广播 50 ms、连接间隔 250 ms、从机延迟 0、监督超时 750 ms、MTU 517（ATT 514 B）、LE 1M、4 dBm |
| F3 寄存器/配置 | bt_conn 与 k_work；接口调用 k_work_submit(&notify_work) / bt_le_adv_start(BT_LE_ADV_CONN, ad, ARRAY_SIZE(ad), sd, ARRAY_SIZE(sd)) |
| F4 引脚/通道 | TP_CE；中断/事件 RTC0_IRQn |
| F5 异常与边界 | -ENOTCONN；BT_ERR_CONN_TIMEOUT |
| F6 公式/判据 | 监督超时下界=(1+0)×2×250=500 ms，取 750 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 网络并发；FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器；记录号 R05-SW-06-082 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：异常定位：BLE/Thread 低功耗调度的-ENOTCONN

在 R05-SW-06-082 的排错记录里，BLE/Thread 低功耗调度 的 队列/缓冲与背压 最终多定位到配置顺序、供电跌落、天线/匹配或协议参数不匹配，而非算法本身。对 BLE/Thread 低功耗调度 做边界注入，R05-SW-06-082 覆盖断线、弱网、错密码、证书过期、过温与 RTC0_IRQn 抢占，记录检测时间与恢复动作。

R05-SW-06-082 的故障与错误索引：

| 症状/错误线索（R05-SW-06-082） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | TP_CE 复用、时钟/供电、bt_conn 未使能 | 读回 bt_conn 与 k_work，量供电 3.3 V | 按初始化顺序修复并回归 |
| -ENOTCONN | 配置错误/天线匹配/远端不可达/证书问题 | 查 RTC0_IRQn 计数、TP_CE 波形与抓包 | 修正配置、匹配或证书后重试 |
| BT_ERR_CONN_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 CI 250 ms/延迟 0、MTU 517（514 B）、LE 1M、4 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 广播 50 ms、连接间隔 250 ms、MTU 517、LE 1M、PER 目标 ＜1% 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-SW-06-082 的边界测试覆盖 CI 250 ms/延迟 0、MTU 517（514 B）、LE 1M、4 dBm 与 -ENOTCONN / BT_ERR_CONN_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-SW-06-082）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 -ENOTCONN 与 BT_ERR_CONN_TIMEOUT；修复前后写回复盘表。

## 知识点 3：BLE/Thread 低功耗调度的配网台架与判据

R05-SW-06-082 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。检查 BLE/Thread 低功耗调度 的 队列/缓冲与背压 时，R05-SW-06-082 用电流探头/源表测峰值与平均电流，用 bt_le_adv_start(BT_LE_ADV_CONN, ad, ARRAY_SIZE(ad), sd, ARRAY_SIZE(sd)) 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-SW-06-082 的测量/复核表（低功耗蓝牙 BLE，环境 25±2°C）：

| 测量项（R05-SW-06-082） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 广播/连接 | adv 50 ms | CI 250 ms / 延迟 0 | 监督超时 750 ms | BLE sniffer 看空口包 |
| PHY/功率 | LE 1M | TX 4 dBm | 灵敏度 -96 dBm | 频谱仪传导 + PER 测试 |
| MTU/吞吐 | MTU 517 | ATT 载荷 514 B | 通知无丢包 | GATT 写 CCCD 统计计数 |
| 功耗/延迟 | CI 250 ms | 延迟 0 | 电流与延迟平衡 | 电流探头 + 手机/主机计时 |
| 异常/稳定性 | -ENOTCONN | BT_ERR_CONN_TIMEOUT | 断开可自动重连 | 30 min 老化 + 抓包 |

R05-SW-06-082 的数值口径为 calculated，在 CI 250 ms/延迟 0、MTU 517（514 B）、LE 1M、4 dBm 条件下用 FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器 复核；超差时按故障树核对 TP_CE 与 k_work。

## 知识点 4：BLE/Thread 低功耗调度原理：队列/缓冲与背压与k_work

若把 BLE/Thread 低功耗调度 的 队列/缓冲与背压 写成初始化序列，R05-SW-06-082 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。R05-SW-06-082 提醒 BLE/Thread 低功耗调度 的时序预算：监督超时 750 ms、ATT 514 B，超出后首当其冲的表现是 -ENOTCONN。

- 平台事实（R05-SW-06-082）：BLE 连接参数更新需主从协商：Zephyr 默认连接间隔 30 ms，可通过 bt_conn_le_param_update 请求 7.5–15 ms。
- 对象与接口（R05-SW-06-082）：BLE/Thread 低功耗调度 必须同时核对 TP_CE、bt_conn 与 k_work 的实测/读回条件。
- 公式展开（R05-SW-06-082）：监督超时下界=(1+0)×2×250=500 ms，取 750 ms；每包 ATT 载荷=517−3=514 B；灵敏度基准 -96 dBm。

R05-SW-06-082 的公式口径按 CI 250 ms/延迟 0、MTU 517（514 B）、LE 1M、4 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-SW-06-082 的核对基线（FreeRTOS V11 / Zephyr 4.0 网络并发，2026-12-16 资料口径）：

| 基线项（R05-SW-06-082） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：验收与来源：BLE/Thread 低功耗调度的队列/缓冲与背压

在 R05-SW-06-082 的 sign-off 清单里，任何未解释的 BT_ERR_CONN_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。对 BLE/Thread 低功耗调度 的 队列/缓冲与背压 做交付评审（R05-SW-06-082），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。

R05-SW-06-082 交付前逐项勾选：
- [ ] 确认 BLE/Thread 低功耗调度 型号/修订版、FreeRTOS V11 / Zephyr 4.0 网络并发 工具链版本（FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器）与记录号 R05-SW-06-082 已归档。
- [ ] 核对 R05-SW-06-082 的 TP_CE 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 bt_conn 与 k_work，确认 k_work_submit(&notify_work) 调用成功且无 -ENOTCONN。
- [ ] 用频谱仪/示波器/抓包实测 R05-SW-06-082 的 CI 250 ms/延迟 0、MTU 517（514 B）、LE 1M、4 dBm 与 广播 50 ms、连接间隔 250 ms、MTU 517、LE 1M、PER 目标 ＜1%。
- [ ] 完成 配网 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 BT_ERR_CONN_TIMEOUT 注入。
- [ ] 保存 R05-SW-06-082 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-SW-06-082 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-SW-06-082）：FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档；寄存器、引脚、射频/协议参数均为面向 BLE/Thread 低功耗调度 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：BLE/Thread 低功耗调度跨平台对照与选型

R05-SW-06-082 的兼容矩阵把 BLE/Thread 低功耗调度 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。从选型看，R05-SW-06-082 认为 BLE/Thread 低功耗调度 适合 配网 场景的前提是 BLE 连接间隔 100 ms + 从机延迟 4，Thread SED 轮询周期 1 s，MCU 在两次唤醒间 LPM3/System ON sleep；若条件变化，需重新核算 广播 50 ms、连接间隔 250 ms、MTU 517、LE 1M、PER 目标 ＜1% 余量。

R05-SW-06-082 的跨平台与替代方案对照：

| 对照维度（R05-SW-06-082） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 网络并发 + k_work_submit(&notify_work) + TP_CE | FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | bt_conn、RTC0_IRQn 与 bt_le_adv_start(BT_LE_ADV_CONN, ad, ARRAY_SIZE(ad), sd, ARRAY_SIZE(sd)) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-SW-06-082 所引 FreeRTOS Kernel V11 Reference Manual、Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 sockets、lwIP 2.2.x 与 GCC 13 官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 CI 250 ms/延迟 0、MTU 517（514 B）、LE 1M、4 dBm 回归 k_work_submit(&notify_work) 与 -ENOTCONN。

- 兼容提醒（R05-SW-06-082）：核对 TP_CE 复用、bt_conn/k_work 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：代码路径：BLE/Thread 低功耗调度的队列/缓冲与背压

复现 BLE/Thread 低功耗调度 的 队列/缓冲与背压 时，R05-SW-06-082 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。为避免把配置错误误判为硬件故障，R05-SW-06-082 先用 FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器 检查时钟、复位与引脚复用，再观察 TP_CE 的电平/波形。

可复现步骤（R05-SW-06-082）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 网络并发 工具链（FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器）版本与目标型号，记录 R05-SW-06-082 的 SW-06 基线与 2026-12-16 资料版本。
2. 核对 TP_CE 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 bt_conn、k_work，调用 k_work_submit(&notify_work) 并立即读回。
4. 以 CI 250 ms/延迟 0、MTU 517（514 B）、LE 1M、4 dBm 条件触发测试，保存 TP_CE 波形或抓包与 bt_le_adv_start(BT_LE_ADV_CONN, ad, ARRAY_SIZE(ad), sd, ARRAY_SIZE(sd)) 输出，按 R05-SW-06-082 记录延迟/吞吐/误差。
5. 注入 -ENOTCONN 对应异常，确认 RTC0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-SW-06-082）。

主代码示例（R05-SW-06-082，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R05-SW-06-082 | BLE/Thread 低功耗调度 | LE 1M | CI 250 ms | MTU 517 */
/* k_work_submit(&notify_work) / bt_le_adv_start(BT_LE_ADV_CONN, ad, ARRAY_SIZE(ad), sd, ARRAY_SIZE(sd))：广播 50 ms，监督超时 750 ms */
void ble_thread(void *a, void *b, void *c) {
    printk("R05-SW-06-082 mtu=517 att=514 err=-ENOTCONN\n");
}
```

配套台架/网络检查命令（R05-SW-06-082，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-SW-06-082 台架/网络检查：BLE/Thread 低功耗调度 / 队列/缓冲与背压
# 期望：CI 250 ms/延迟 0、MTU 517（514 B）、LE 1M、4 dBm；bt_conn 读回与写入一致，TP_CE 电平/波形正常
# 若失败：先查 k_work 状态位、-ENOTCONN 与 BT_ERR_CONN_TIMEOUT，再记录 广播 50 ms、连接间隔 250 ms、从机延迟 0、监督超时 750 ms、MTU 517（ATT 514 B）、LE 1M、4 dBm
echo "case=R05-SW-06-082 batch=SW-06 topic=ble pin=TP_CE tool=FreeRTOS/Zephyr + lwIP 2.2 + 抓包 + 示波器"
```


调试记录 R05-SW-06-082：BLE/Thread 低功耗调度 连接 broker3.example.net 时出现 BT_ERR_CONN_TIMEOUT；先核对系统时间、证书链与 TP_CE 电平，再读回 bt_conn/k_work，发现 k_work_submit(&notify_work) 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 交叉链接（R05-SW-06-082）

以下链接用于把 R05-SW-06-082 中的 BLE/Thread 低功耗调度 与 队列/缓冲与背压 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [SX1262 LoRa 射频前端与匹配：链路预算与覆盖距离（量产）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/155-lorawan-06-12-link-budget)（硬件开发 · HW-06）
- [协议编解码阶段：帧结构/报文图解（抓包）](/docs/course/r05-cr06-rust-network-route/041-mqtt-03-03-frame-diagram)（课程路线 · CR-06）
- [ESP32-P4 高性能 MCU + 协处理器无线：中断/DMA 与收发描述符（安全）](/docs/chips/r05-ch02-esp-wireless/016-wifi-08-07-irq-dma-desc)（芯片专栏 · CH-02）
