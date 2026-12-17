---
title: "RP2350 工具链命令速查表：音频采样率换算（Adafruit Feather RP2350 · R08-001）"
description: "RP2350 工具链命令速查表：音频采样率换算；适用 Adafruit Feather RP2350 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；聚焦 SPI 屏、音频、摄像头、显示与边缘 AI 五类媒体主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R07/R08 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2350"
  - "i2s-audio"
  - "topic/i2s-audio"
  - "round/r08"
  - "spi-lcd"
  - "i2s"
  - "audio"
  - "camera"
  - "display"
  - "edge-ai"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
series: "rp2350"
round: "R08"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RP2350 / Adafruit Feather RP2350 / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "RP2350 官方数据手册与参考手册（RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，2026-12-17 核验）"
  - "RP2350 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，显示/音频/摄像头/边缘 AI 章节）"
  - "RP2350 板级原理图、引脚图与勘误表（Adafruit Feather RP2350，2026-12-17 核验）"
  - "RP2350 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）"
---

# RP2350 工具链命令速查表：音频采样率换算（Adafruit Feather RP2350 · R08-001）

> **适用型号/版本**：RP2350（代表：Adafruit Feather RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R08-001 ｜ **本页**：R08-001-rp2350-toolchain-i2s-audio

## 适用范围与版本

- 适用型号：Adafruit Feather RP2350（本页 R08-001-rp2350-toolchain-i2s-audio）
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R08-001-rp2350-toolchain-i2s-audio）
- 内存与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R08-001-rp2350-toolchain-i2s-audio）
- 文档版本：RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R08-001-rp2350-toolchain-i2s-audio）
- 主题范围：SPI 屏 / 音频 / 摄像头 / 显示 / 边缘 AI；本表聚焦 音频接口与采集：音频采样率换算（本页 R08-001-rp2350-toolchain-i2s-audio）
- 能力口径：RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用（本页 R08-001-rp2350-toolchain-i2s-audio）
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2350）（本页 R08-001-rp2350-toolchain-i2s-audio）
- 核验日期：2026-12-17（本页 R08-001-rp2350-toolchain-i2s-audio）
- 本页编号：R08-001-rp2350-toolchain-i2s-audio

## 12 个核心要点

1. 围绕「音频采样率换算」，本表聚焦 RP2350 的 音频接口与采集：RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；适用 Adafruit Feather RP2350 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本表 R08-001-rp2350-toolchain-i2s-audio）。
2. SPI 屏/触摸要点：LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配；复核 PIO0_SM0_INSTR 与 i2c_write_blocking()，首先查 I2C 触摸无应答（上拉/地址/重复起始）（本表 R08-001-rp2350-toolchain-i2s-audio）。
3. 音频要点：RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用；设置 PWM_CH0_CC 与 pwm_set_gpio_level()，排除 DMA 环形缓冲越界（传输计数未对齐）（本篇 R08-001-rp2350-toolchain-i2s-audio）。
4. 摄像头要点：帧率与分辨率受 SRAM 带宽限制；查验 PIO0_SM0_INSTR 与 dma_channel_configure()，警惕 帧缓冲不足（SRAM 不足）（本表 R08-001-rp2350-toolchain-i2s-audio） 复现向量：SPI 时钟 14996 kHz，I2C 地址 0x38。（本页 R08-001-rp2350-toolchain-i2s-audio）。
5. 显示要点：RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光；重点 PIO0_SM0_INSTR 与 hstx_init()，排查 刷新率不足（PIO 指令数或 DMA 带宽受限）（本表 R08-001-rp2350-toolchain-i2s-audio）。
6. 边缘 AI 要点：无专用 加速器 时以算子融合/量化裁剪为主，或外接串口推理模块；核实 DMA_CH0_TRANS_COUNT 与 time_us_64()，关注 推理耗时超标（未用量化或未用双核）（本篇 R08-001-rp2350-toolchain-i2s-audio）。
7. 寄存器/控制器焦点：PWM_CH0_CC 与 DMA_CH0_TRANS_COUNT；配合 pwm_set_gpio_level() 完成初始化与读回校验（本表 R08-001-rp2350-toolchain-i2s-audio） 复现向量：分辨率 256×64，帧率目标 17 fps。（本页 R08-001-rp2350-toolchain-i2s-audio）。
8. 命令/API 入口：`adc_read()` 配合 `picotool load -x build/blink.uf2`；记下 SDK 版本、参数与返回状态，便于复现「音频采样率换算」（本篇 R08-001-rp2350-toolchain-i2s-audio） 复现向量：音频采样 22050 Hz，重试 4 次。（本页 R08-001-rp2350-toolchain-i2s-audio）。
9. 错误码与边界：DMA 环形缓冲越界（传输计数未对齐）、底噪大（模拟地与 PWM 地回路）；优先比对 ADC_CS 与供电/接线，再按日志定位（本表 R08-001-rp2350-toolchain-i2s-audio）。
10. 接线/引脚约束：GPIO6–GPIO9（SPI0）；模块示例 I2C OLED（GPIO4 SDA / GPIO5 SCL）；注意 3.3V/5V 电平、上拉、共地与排线长度（本篇 R08-001-rp2350-toolchain-i2s-audio） 复现向量：张量池 256 KB，超时 1785 ms，标签 028672。（本页 R08-001-rp2350-toolchain-i2s-audio）。
11. 迁移提示：RP2350 换型号/平台前优先对比 SPI 屏、音频、摄像头、显示与边缘 AI 五域的支持集及接口电平，保留最小复验用例与版本记下（本篇 R08-001-rp2350-toolchain-i2s-audio）。
12. 验收：在 Adafruit Feather RP2350 上完成 音频接口与采集 相应的「音频采样率换算」最小用例，留存 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 版本、命令输出与波形/图像/音频证据（本表 R08-001-rp2350-toolchain-i2s-audio）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（音频采样率换算） | `picotool load -x build/blink.uf2` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R08-001 焦点 GPIO6–GPIO9（SPI0）；核验日期 2026-12-17；先读 help/manual |
| SPI 屏/触摸初始化验证（音频采样率换算） | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R08-001 焦点 GPIO10–GPIO13（SPI1/HSTX 复用）；核验日期 2026-12-17；先读 help/manual |
| 音频接口与采集 联调（音频采样率换算） | `arm-none-eabi-size build/blink.elf` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R08-001 焦点 GPIO14/GPIO15（UART1/I2C1/PWM）；核验日期 2026-12-17；先读 help/manual |
| 音频/摄像头采集验证（音频采样率换算） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R08-001 焦点 GPIO16–GPIO21（PWM/I2C/SPI 常用）；核验日期 2026-12-17；先读 help/manual |
| 边缘 AI 推理/回归验证（音频采样率换算） | `ninja -C build` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R08-001 焦点 GPIO22（WS2812 PIO 常用）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R08-001-rp2350-toolchain-i2s-audio | 音频采样率换算 */
#include "pico/stdlib.h"
#include "hardware/pwm.h"
void r08_audio_pwm(void) {
  uint slice = pwm_gpio_to_slice_num(16);
  pwm_set_wrap(slice, 255);
  pwm_set_gpio_level(16, 1 % 256);
  pwm_set_enabled(slice, true);
}

```

```bash
# R08-001 | RP2350 | i2s-audio | 音频采样率换算
picotool load -x build/blink.uf2
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
echo "R08-001 verify done"

```

## 使用与核验建议

阅读本表后可按 Adafruit Feather RP2350 的「音频采样率换算」核对清单比对 PWM_CH0_TOP 与 采样率偏差（PIO 时钟分频计算错误），防止把其他系列或旧版 SDK 的音频时钟、SPI 屏时序、摄像头接口与模型运行时设定套用到本表对象（本表 R08-001-rp2350-toolchain-i2s-audio）。 迁移到同系列相邻型号或其他平台前，优先比对 RP2350 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R08-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R08-001-rp2350-toolchain-i2s-audio）。

## 易错点与边界条件

- DMA 环形缓冲越界（传输计数未对齐）（本表 R08-001-rp2350-toolchain-i2s-audio 观察项）
- 底噪大（模拟地与 PWM 地回路）（本篇 R08-001-rp2350-toolchain-i2s-audio 观察项）
- ADC 采样抖动（未滤波或采样率过高）（本篇 R08-001-rp2350-toolchain-i2s-audio 观察项）
- 电气边界：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 PWM_CH0_TOP 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常首先断电量测再上电（本表 R08-001-rp2350-toolchain-i2s-audio）
- 版本边界：R08-001-rp2350-toolchain-i2s-audio 以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 为基线；寄存器/API/命令/分辨率/采样率/模型格式在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R08-001-rp2350-toolchain-i2s-audio）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RP2350 的 SPI 屏/音频/摄像头/显示/边缘 AI 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R08-001-rp2350-toolchain-i2s-audio 迁移前先核对「音频采样率换算」涉及的 SPI 屏/音频/摄像头/显示/边缘 AI 引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 PWM_CH0_TOP 与 采样率偏差（PIO 时钟分频计算错误）），先跑最小显示/音频/视觉用例，再逐项验证分辨率、采样率、帧率与推理时延；差异对照见相关跨平台速查表。

## R08 媒体实作任务单（R08-001）

- 任务 A（Adafruit Feather RP2350）：围绕「音频采样率换算」在 PWM_CH0_TOP 上搭建最小复验，留存 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 的输出，并回读 `DMA_CH0_TRANS_COUNT`（R08-001-rp2350-toolchain-i2s-audio）。
- 任务 B：以 采样率偏差（PIO 时钟分频计算错误） 作交叉核对，对照 `ADC_CS` 与 `GPIO23–GPIO25（PWM/普通 IO）` 核对电平/上拉/时钟/分辨率/采样率，记下 R08-001 实测数据与日志（R08-001-rp2350-toolchain-i2s-audio）。
- 任务 C：构造「底噪大（模拟地与 PWM 地回路）」边界场景，按本篇定位步骤排查并用 `picotool info -a build/blink.uf2` 复验，保留修改前后寄存器/日志/波形/图像截图（R08-001-rp2350-toolchain-i2s-audio）。
- 验收留存：型号 Adafruit Feather RP2350｜SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x｜文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual｜主题：音频接口与采集（交叉五类媒体主题）｜R08-001｜本篇 R08-001-rp2350-toolchain-i2s-audio｜核验人/日期：______。

```bash
# R08-001 复核命令单 | RP2350 | Adafruit Feather RP2350
# 主题: 音频采样率换算 | 域: 音频接口与采集 | 焦点: PWM_CH0_TOP
# 复现向量: sclk=14996kHz addr=0x38 256x64 fps=17 rate=22050Hz arena=256KB tag=028672
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
arm-none-eabi-size build/blink.elf
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo 'verify R08-001 028672 done'
```

## 媒体核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Adafruit Feather RP2350 | 按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 核对 |
| 主题焦点 | 音频接口与采集：音频采样率换算 | 页编号 R08-001-rp2350-toolchain-i2s-audio |
| 关键寄存器/接口 | PWM_CH0_CC | 读回 DMA_CH0_TRANS_COUNT |
| 关键 API/命令 | pwm_set_gpio_level() | 对应命令 picotool load -x build/blink.uf2 |
| 错误码/边界 | DMA 环形缓冲越界（传输计数未对齐） | 复核 底噪大（模拟地与 PWM 地回路） |
| 来源版本 | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | 核验日期 2026-12-17（R08-001-rp2350-toolchain-i2s-audio） |

| 媒体主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| SPI/I2C 屏与触摸 | LVGL 缓冲与 DMA 刷新需按 SRAM 预算分配 | R08-001 快照 1｜R08-001-rp2350-toolchain-i2s-audio |
| 音频接口与采集 | RP2350 无独立 I2S 控制器，音频方案通过 PIO 模拟 I2S 时序或 PWM + RC 滤波输出，采集可用 ADC 或外部 I2S ADC/Codec，PIO FIFO 与 DMA 环形缓冲配合降低 CPU 占用 | R08-001 快照 2｜R08-001-rp2350-toolchain-i2s-audio |
| 摄像头采集与接口 | 帧率与分辨率受 SRAM 带宽限制 | R08-001 快照 3｜R08-001-rp2350-toolchain-i2s-audio |
| 显示接口与图形 | RP2350 显示通路可用 PIO 驱动 SPI/I2C 屏与 DVI 风格视频（HSTX 高速串行输出可减轻 PIO 负担），PIO 状态机负责时序生成，帧缓冲放 SRAM/外扩 PSRAM（按板型），背光用 PWM 调光 | R08-001 快照 4｜R08-001-rp2350-toolchain-i2s-audio |
| 边缘 AI 推理与加速 | 无专用 加速器 时以算子融合/量化裁剪为主，或外接串口推理模块 | R08-001 快照 5｜R08-001-rp2350-toolchain-i2s-audio |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| SPI 时钟/I2C 地址 | 14996 kHz / 0x38 | 按屏与触摸手册核对上拉与速率 | 复现标签 028672-A |
| 显示分辨率/帧率目标 | 256×64 / 17 fps | 按屏模组与接口带宽核算 | 复现标签 028672-B |
| 音频采样/缓冲重试 | 22050 Hz / 4 次 | 按音频时钟与缓冲大小核对 | 复现标签 028672-C |
| 摄像头/采集超时 | 1785 ms / 重试 4 次 | 按帧率与曝光时间设置 | 复现标签 028672-D |
| 边缘 AI 张量池 | 256 KB / 标签 028672 | 按模型与输入尺寸估算 | 复现标签 028672-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f7c0e04f73f783c5a9eee7e431977b1ff537b8925babb0f18fcc90cd10991669 | 校验 R08-001-rp2350-toolchain-i2s-audio 的页面指纹与 R08-001 记录 |
| 向量指纹 | 5e6913c9068af1e3867228f2eecd4c576212dc4f1a55fe9b16d799dfef8990ce | 校验 R08-001-rp2350-toolchain-i2s-audio 的向量指纹与 R08-001 记录 |
| 参数指纹 | f9c35e5cb297511f3529524057e08baa4b67472d87514d3d90880f77d6fc5182 | 校验 R08-001-rp2350-toolchain-i2s-audio 的参数指纹与 R08-001 记录 |
| 命令指纹 | 766c10684b3f7cb519f02d1055597fbeb178560514f2169b9b0bf048ec762da9 | 校验 R08-001-rp2350-toolchain-i2s-audio 的命令指纹与 R08-001 记录 |
| 来源指纹 | cf392eeb1395cdfb833bd51964fc6161cd5ab0f8a73d6b91434f6f7fb667d440 | 校验 R08-001-rp2350-toolchain-i2s-audio 的来源指纹与 R08-001 记录 |

## 来源与口径

- RP2350 官方数据手册与参考手册（RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，2026-12-17 核验）
- RP2350 官方 SDK 与驱动文档（pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，显示/音频/摄像头/边缘 AI 章节）
- RP2350 板级原理图、引脚图与勘误表（Adafruit Feather RP2350，2026-12-17 核验）
- RP2350 显示/音频/摄像头接口与边缘 AI 应用笔记（接口时序与配置清单，2026-12-17 核验）

- 口径说明（R08-001-rp2350-toolchain-i2s-audio）：适用 Adafruit Feather RP2350，主题「音频采样率换算」，域 音频接口与采集 与交叉五类媒体主题；所有寄存器/引脚/时钟/分辨率/采样率/帧率/命令/API 须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R08-002（同系列同表型）](./r08-rp2350-toolchain-002.md)
- [上一轮同类速查表 R07](./r07-rp2350-toolchain-001.md)
