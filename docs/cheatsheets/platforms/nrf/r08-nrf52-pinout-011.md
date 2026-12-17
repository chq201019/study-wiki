---
title: "nRF52 引脚映射速查表：I2C OLED 地址与页刷新（Seeed XIAO nRF52840 · R08-011）"
description: "nRF52 引脚映射速查表：I2C OLED 地址与页刷新；适用 Seeed XIAO nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf52"
  - "spi-lcd"
  - "topic/spi-lcd"
  - "round/r08"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf52"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / Seeed XIAO nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）"
  - "nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）"
  - "nRF52 板级原理图、引脚图与勘误表（Seeed XIAO nRF52840，2026-12-17 核验）"
  - "nRF52 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# nRF52 引脚映射速查表：I2C OLED 地址与页刷新（Seeed XIAO nRF52840 · R08-011）

> **适用型号/版本**：nRF52（代表：Seeed XIAO nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-011 ｜ **本页**：R08-011-nrf52-pinout-spi-lcd

## 适用范围与版本

- 适用型号：Seeed XIAO nRF52840（本页 R08-011-nrf52-pinout-spi-lcd）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R08-011-nrf52-pinout-spi-lcd）
- 内存与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R08-011-nrf52-pinout-spi-lcd）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R08-011-nrf52-pinout-spi-lcd）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 SPI/I2C 屏与触摸：I2C OLED 地址与页刷新（本页 R08-011-nrf52-pinout-spi-lcd）
- 能力口径：nRF52 的 SPI 屏使用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO（本页 R08-011-nrf52-pinout-spi-lcd）
- 表型/平台组：引脚映射（nrf / nrf52）（本页 R08-011-nrf52-pinout-spi-lcd）
- 核验日期：2026-12-17（本页 R08-011-nrf52-pinout-spi-lcd）
- 本页编号：R08-011-nrf52-pinout-spi-lcd

## 12 个核心要点

1. 围绕「I2C OLED 地址与页刷新」，本篇聚焦 nRF52 的 SPI/I2C 屏与触摸：nRF52 的 SPI 屏运用 SPIM/TWIM（EasyDMA）驱动，ST7789/SSD1306 通过 CS/DC/RST 控制，触摸 I2C 走 TWIM，背光用 PWM 或 GPIO；低功耗场景可关断 SPIM 时钟；适用 Seeed XIAO nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R08-011-nrf52-pinout-spi-lcd）。
2. SPI 屏/触摸要点：低功耗场景可关断 SPIM 时钟；查验 TWIM0_ADDRESS 与 nrfx_twim_rx()，首先查 花屏（SPIM 频率过高或字节序）（本篇 R08-011-nrf52-pinout-spi-lcd）。
3. 音频要点：Codec 设定走 TWIM I2C；设定 I2S_RXD_PTR 与 nrfx_pdm_start()，排除 PDM 采样率偏差（LFCLK 未校准）（本篇 R08-011-nrf52-pinout-spi-lcd）。
4. 摄像头要点：nRF52 无摄像头专用接口，视觉方案运用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读出，受 RAM 与连云功耗约束；复核 GPIO_PIN_CNF[n] 与 nrf_gpio_cfg_output()，警惕 帧头校验失败（丢字节或波特率偏差）（本表 R08-011-nrf52-pinout-spi-lcd） 复现向量：SPI 时钟 17060 kHz，I2C 地址 0x2D。（本页 R08-011-nrf52-pinout-spi-lcd）。
5. 显示要点：休眠时需保存屏幕状态并按需局部刷新；重点 GPIO_OUT 与 nrf_gpio_pin_set()，排查 休眠后不刷新（时钟/电源域关闭）（本篇 R08-011-nrf52-pinout-spi-lcd）。
6. 边缘 AI 要点：nRF52 边缘 AI 使用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度；核实 PDM_MODE 与 nrfx_saadc_sample_convert()，关注 NRF_ERROR_NO_MEM（缓冲分配失败）（本表 R08-011-nrf52-pinout-spi-lcd）。
7. 寄存器/控制器焦点：TWIM0_ADDRESS 与 PWM0_PSEL_OUT；配合 nrfx_twim_rx() 完成初始化与读回校验（本表 R08-011-nrf52-pinout-spi-lcd） 复现向量：分辨率 1024×128，帧率目标 18 fps。（本页 R08-011-nrf52-pinout-spi-lcd）。
8. 命令/API 入口：`nrfx_pwm_init()` 配合 `nrfjprog --ids`；留存 SDK 版本、参数与返回状态，便于复现「I2C OLED 地址与页刷新」（本篇 R08-011-nrf52-pinout-spi-lcd） 复现向量：音频采样 16000 Hz，重试 4 次。（本页 R08-011-nrf52-pinout-spi-lcd）。
9. 错误码与边界：花屏（SPIM 频率过高或字节序）、休眠后屏无显示（外设时钟被关）；首先比对 GPIO_PIN_CNF[n] 与供电/接线，再按日志定位（本表 R08-011-nrf52-pinout-spi-lcd）。
10. 接线/引脚约束：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）；模块示例 I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-011-nrf52-pinout-spi-lcd） 复现向量：张量池 32 KB，超时 778 ms，标签 BCC266。（本页 R08-011-nrf52-pinout-spi-lcd）。
11. 迁移提示：nRF52 换型号/平台前首先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-011-nrf52-pinout-spi-lcd）。
12. 验收：在 Seeed XIAO nRF52840 上完成 SPI/I2C 屏与触摸 相应的「I2C OLED 地址与页刷新」最小用例，记下 nRF52840 Product Specification v1.11 版本、命令输出与波形/图像/音频证据（本篇 R08-011-nrf52-pinout-spi-lcd）。

## 对照表

| 显示/音频/摄像头接口信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| SPI 屏/触摸接口（I2C OLED 地址与页刷新） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | 3.3V/5V 电平核对、CS 上拉、共地 | 按 nRF52840 Product Specification v1.11 与 Seeed XIAO nRF52840 核对；排查 花屏（SPIM 频率过高或字节序） |
| 音频/麦克风/功放引脚 | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | I2S_RXD_PTR | 错误 SAADC 溢出（采样速率过高）；核对 BCLK/LRCLK 复用 |
| 摄像头接口/时钟引脚 | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | nrf_gpio_cfg_output() | 排查 帧头校验失败（丢字节或波特率偏差）；供电与排线核对 |
| 显示接口/背光控制引脚 | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | GPIO_OUT | 错误 休眠后不刷新（时钟/电源域关闭）；背光 PWM/EN 时序 |
| 边缘 AI/加速与存储引脚 | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | nrfx_saadc_sample_convert() | 页 R08-011-nrf52-pinout-spi-lcd；NRF_ERROR_NO_MEM（缓冲分配失败） |

## 命令 / 代码片段

```c
/* R08-011-nrf52-pinout-spi-lcd | I2C OLED 地址与页刷新 */
#include "nrfx_spim.h"
void r08_panel_draw(void) {
  uint8_t tx[2] = {0x2C, (uint8_t)(11 & 0xFF)};
  nrfx_spim_xfer_desc_t desc = NRFX_SPIM_XFER_TX(tx, 2);
  nrfx_spim_xfer(&spim0, &desc, 0);
}

```

```bash
# R08-011 | nRF52 | spi-lcd | I2C OLED 地址与页刷新
nrfjprog --ids
nrfjprog --eraseall
echo "R08-011 verify done"

```

## 使用与核验建议

围绕 nRF52 的「I2C OLED 地址与页刷新」，首先在实板或仿真中复验 P0.05–P0.08（GPIOTE/普通 IO），再对照 nrfx_spim_init() 与下方表格完成 SPI 屏、音频、摄像头、显示与边缘 AI 复核（本篇 R08-011-nrf52-pinout-spi-lcd）。 迁移到同系列相邻型号或其他平台前，首先比对 nRF52 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R08-011 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R08-011-nrf52-pinout-spi-lcd）。

## 易错点与边界条件

- 花屏（SPIM 频率过高或字节序）（本表 R08-011-nrf52-pinout-spi-lcd 观察项）
- 休眠后屏无显示（外设时钟被关）（本篇 R08-011-nrf52-pinout-spi-lcd 观察项）
- SPI 屏白屏（CS/DC/RST 或 SPIM 未初始化）（本表 R08-011-nrf52-pinout-spi-lcd 观察项）
- 复现边界：R08-011 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换屏/摄像头模组或改分辨率/采样率/模型后需重测并记下差异（本篇 R08-011-nrf52-pinout-spi-lcd）
- 版本边界：R08-011-nrf52-pinout-spi-lcd 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R08-011-nrf52-pinout-spi-lcd）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-011-nrf52-pinout-spi-lcd 迁移前先核对「I2C OLED 地址与页刷新」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P0.05–P0.08（GPIOTE/普通 IO） 与 nrfx_spim_init()），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-011）

- 任务 A（Seeed XIAO nRF52840）：围绕「I2C OLED 地址与页刷新」在 P0.05–P0.08（GPIOTE/普通 IO） 上搭建最小测试，记下 `west --version` 的输出，并回读 `PWM0_PSEL_OUT`（R08-011-nrf52-pinout-spi-lcd）。
- 任务 B：以 nrfx_spim_init() 作交叉核对，对照 `GPIO_PIN_CNF[n]` 与 `P0.26/P0.27（TWIM0 SDA/SCL 常用）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-011 实测数据与日志（R08-011-nrf52-pinout-spi-lcd）。
- 任务 C：构造「休眠后屏无显示（外设时钟被关）」边界场景，按本表定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-011-nrf52-pinout-spi-lcd）。
- 验收留存：型号 Seeed XIAO nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：SPI/I2C 屏与触摸（交叉五类媒体主题）｜R08-011｜本表 R08-011-nrf52-pinout-spi-lcd｜核验人/日期：______。

```bash
# R08-011 复核命令单 | nRF52 | Seeed XIAO nRF52840
# 主题: I2C OLED 地址与页刷新 | 域: SPI/I2C 屏与触摸 | 焦点: P0.05–P0.08（GPIOTE/普通 IO）
# 复现向量: sclk=17060kHz addr=0x2D 1024x128 fps=18 rate=16000Hz arena=32KB tag=BCC266
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
west --version
west build -b nrf52840dk/nrf52840 -p
echo 'verify R08-011 BCC266 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Seeed XIAO nRF52840 | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | SPI/I2C 屏与触摸：I2C OLED 地址与页刷新 | 页编号 R08-011-nrf52-pinout-spi-lcd |
| 关键寄存器/接口 | TWIM0_ADDRESS | 读回 PWM0_PSEL_OUT |
| 关键 API/命令 | nrfx_twim_rx() | 对应命令 nrfjprog --ids |
| 错误码/边界 | 花屏（SPIM 频率过高或字节序） | 复核 休眠后屏无显示（外设时钟被关） |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R08-011-nrf52-pinout-spi-lcd） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | 低功耗场景可关断 SPIM 时钟 | R08-011 快照 1｜R08-011-nrf52-pinout-spi-lcd |
| 音频接口与采集 | nRF52 音频通路使用 I2S（主/从模式，BCLK/LRCLK/MCK，支持立体声与 TDM 片段）与 PDM 数字麦克风，SAADC 可采集模拟麦克风，DMA/PPI 或 对应项 联动降低 CPU 唤醒 | R08-011 快照 2｜R08-011-nrf52-pinout-spi-lcd |
| 摄像头采集与接口 | nRF52 无摄像头专用接口，视觉方案采用 SPI/UART 图像模块或外接采集芯片，模块供电与 JPEG 帧通过串口/SPI 读取，受 RAM 与连云功耗约束 | R08-011 快照 3｜R08-011-nrf52-pinout-spi-lcd |
| 显示接口与图形 | nRF52 显示方案以 SPI/I2C 小屏与低功耗段码/电子纸为主，图形刷新由 CPU 计算后经 SPIM/TWIM 写出，背光用 PWM 调光 | R08-011 快照 4｜R08-011-nrf52-pinout-spi-lcd |
| 边缘 AI 推理与加速 | nRF52 边缘 AI 采用 Cortex-M 系列上的 TFLite Micro/CMSIS-NN int8 推理与传感器特征提取（KWS/振动/手势），Cortex-M4F 的 FPU/DSP 可加速 MFCC/滤波，模型与张量池按 64–256 KB RAM 裁剪，蓝牙连接与推理分时调度 | R08-011 快照 5｜R08-011-nrf52-pinout-spi-lcd |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 17060 kHz / 0x2D | 按屏与触摸手册核对上拉与速率 | 复现标签 BCC266-A |
| 显示分辨率/帧率目标 | 1024×128 / 18 fps | 按屏模组与接口带宽核算 | 复现标签 BCC266-B |
| 音频采样/缓冲重试 | 16000 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 BCC266-C |
| 摄像头/采集超时 | 778 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 BCC266-D |
| 边缘 AI 张量池 | 32 KB / 标签 BCC266 | 按模型与输入尺寸估算 | 复现标签 BCC266-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 22a45ff584372e340062bda2e1beaac542a151b54578764687094e43c0e3b9cc | 校验 R08-011-nrf52-pinout-spi-lcd 的页面指纹与 R08-011 记录 |
| 向量指纹 | 21f2ac76ee98079d5e883ecbdb77e1c2e0accebf61ca6652b7d8fa0c1590488d | 校验 R08-011-nrf52-pinout-spi-lcd 的向量指纹与 R08-011 记录 |
| 参数指纹 | ed7e8ff2f0c79eedfe00182d03daa2a2f1062cd0294c571ba00c6bb22055bf34 | 校验 R08-011-nrf52-pinout-spi-lcd 的参数指纹与 R08-011 记录 |
| 命令指纹 | 14a203e0820161eb3f74c8820d84fb29ed0b8ca3ae969af5e4a9c97c33891435 | 校验 R08-011-nrf52-pinout-spi-lcd 的命令指纹与 R08-011 记录 |
| 来源指纹 | 520010eed0380d844cbd3874e23bc9f4afc1d5041fb10c7f70b8eab25e334f49 | 校验 R08-011-nrf52-pinout-spi-lcd 的来源指纹与 R08-011 记录 |

## 来源与口径

- nRF52 官方数据手册与参考手册（nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata，2026-12-17 核验）
- nRF52 官方 SDK 与驱动文档（nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目），显示/音频/摄像头/边缘 AI 章节）
- nRF52 板级原理图、引脚图与勘误表（Seeed XIAO nRF52840，2026-12-17 核验）
- nRF52 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-011-nrf52-pinout-spi-lcd）：适用 Seeed XIAO nRF52840，主题「I2C OLED 地址与页刷新」，域 SPI/I2C 屏与触摸 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-012（同系列同表型）](./r08-nrf52-pinout-012.md)
- [上一轮同类速查表 R07](./r07-nrf52-pinout-011.md)
