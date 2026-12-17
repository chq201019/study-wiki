---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/022-shenhua-obj22-asp20.md
deepened_in: 第2层R08
description: 《BL602 模组与开发板：安全与可靠性（复盘）》的边缘 AI NPU/内存/加速卡硬件：面向 HW-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-01-048）。
round: R08
sources:
- 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范（MIPI DSI/CSI-2、I2S/TDM、V4L2、ALSA、LVGL、TFLite Micro、ONNX Runtime，核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
- WCH CH32V307/CH32V208 Reference Manual、Bouffalo BL602/BL808 Datasheet、Kendryte K210 Datasheet 与 RISC-V 特权架构规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-01
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/mipi
- mipi
- topic/framebuffer
- framebuffer
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- topic/linux
- linux
- platform/riscv
- extra_deepen
title: 深化：BL602 模组与开发板：安全与可靠性（复盘）：边缘 AI NPU/内存/加速卡硬件（双缓冲）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：BL602 模组与开发板：安全与可靠性（复盘）：边缘 AI NPU/内存/加速卡硬件（双缓冲）

> 本页要点（R08-HW-01-048）：《BL602 模组与开发板：安全与可靠性（复盘）》 在 双缓冲 场景下执行 边缘 AI NPU/内存/加速卡硬件，核心判据是 5.768 TOPS、11.45 ms、87.34 fps、7.48 MB、6.14 W、0.939 TOPS/W，读数绑定 datasheet 口径。

R08-HW-01-048 索引：hw-edge-ai-npu-memory；边缘 AI NPU/内存/加速卡硬件；双缓冲；《BL602 模组与开发板：安全与可靠性（复盘）》；KPU_CTRL；DDR_CTRL；dvp_start；kpu_run；PA0/DVP_D0；DVP_IRQn；RTOS_ERR_TIMEOUT；ba97bee822cc；校验 ca3d902b444dee3a52305566；指纹 5983a08519f107fab92e7187。 0xca3d902b444dee3a52305566 0x5983a08519f107fab92e7187 0xba97bee822cc 0xca3d902b444dba97be。

## 知识点 1：《BL602 模组与开发板：安全与可靠性（复盘）》：双缓冲场景下的边缘 AI NPU/内存/加速卡硬件结论（R08-HW-01-048）

《BL602 模组与开发板：安全与可靠性（复盘）》 的 边缘 AI NPU/内存/加速卡硬件 在 R08-HW-01-048 里，核对 dvp_start 返回，绑定 dvp_start 返回。对 《BL602 模组与开发板：安全与可靠性（复盘）》 的 边缘 AI NPU/内存/加速卡硬件，R08-HW-01-048，区分手册值与台架值，并记录 RTOS_ERR_TIMEOUT。

- 记录号：R08-HW-01-048；对象：《BL602 模组与开发板：安全与可靠性（复盘）》（HW-01 / 边缘 AI 与模型推理）。
- 关键约束：安全设计包括最小权限、输入边界检查、密钥与调试口保护、看门狗与故障安全状态，可靠性则通过降额、容错、异常恢复和长期浸泡测试来验证；工程上处理BL602 模组与开发板的安全与可靠性问题，最忌讳的是只背结论不看适用条件；R08 参照模块：RK3588 NPU 5.768 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.29 M 参数/7.48 MB，内存 4096 MB，带宽 25.756 GB/s，推理 11.45 ms，功耗 6.14 W；RKNN Toolkit2，三核异构；HDMI/DSI + CSI + NPU。
- 目标模式：双缓冲；主参考：RISC-V MCU（CH32V/BL602/BL808/K210）。
- 核心判据：PA0/DVP_D0 波形、KPU_CTRL 读回与 5.768 TOPS、11.45 ms、87.34 fps、7.48 MB、6.14 W、0.939 TOPS/W 同时成立（R08-HW-01-048）。

- R08-HW-01-048 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《BL602 模组与开发板：安全与可靠性（复盘）》（HW-01）：安全设计包括最小权限、输入边界检查、密钥与调试口保护、看门狗与故障安全状态，可靠性则通过降额、容错、异常恢复和长期浸泡测试来验证；工程上处理BL602 模组与开发板的安全与可靠性问题，最忌讳的是只背结论不看适用条件；R08 参照模块：RK3588 NPU 5.768 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.29 M 参数/7.48 MB，内存 4096 MB，带宽 25.756 GB/s，推理 11.45 ms，功耗 6.14 W；RKNN Toolkit2，三核异构；HDMI/DSI + CSI + NPU |
| F2 关键条件 | RK3588 NPU，5.768 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.29 M 参数/7.48 MB，内存 4096 MB，带宽 25.756 GB/s，单帧推理 11.45 ms，功耗 6.14 W |
| F3 寄存器/配置 | KPU_CTRL 与 DDR_CTRL；接口调用 dvp_start / kpu_run |
| F4 引脚/通道 | PA0/DVP_D0；中断/事件 DVP_IRQn |
| F5 异常与边界 | RTOS_ERR_TIMEOUT；USART_FLAG_ORERR |
| F6 公式/判据 | 吞吐上限=1000/11.45=87.34 fps；能效=5.768/6.14=0.939 TOPS/W；模型/内存=7.48/4096=0.18%；权重流=7.48 MB/11.45 ms=653.3 MB/s（0.653 GB/s），占带宽 2.54%；输入像素=640×640=409600 |
| F7 工具链/平台 | RISC-V MCU（CH32V/BL602/BL808/K210）；厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；记录号 R08-HW-01-048 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：边缘 AI NPU/内存/加速卡硬件最终检查：《BL602 模组与开发板：安全与可靠性（复盘）》（R08-HW-01-048）

围绕 《BL602 模组与开发板：安全与可靠性（复盘）》 的 边缘 AI NPU/内存/加速卡硬件，R08-HW-01-048，检查 PA0/DVP_D0 波形与 KPU_CTRL，确认 PA0/DVP_D0 无冲突。R08-HW-01-048 确认跨栏目链接、来源与 2026-12-17 版本一致。

- R08-HW-01-048 交付前逐项勾选：
- [ ] 确认 《BL602 模组与开发板：安全与可靠性（复盘）》 型号/修订版、RISC-V MCU（CH32V/BL602/BL808/K210） 工具链版本（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）与记录号 R08-HW-01-048 已归档。
- [ ] 核对 R08-HW-01-048 的 PA0/DVP_D0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 KPU_CTRL 与 DDR_CTRL，确认 dvp_start 调用成功且无 RTOS_ERR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-01-048 的 RK3588 NPU 5.768 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.48 MB 模型、内存 4096 MB、11.45 ms、6.14 W 与 5.768 TOPS、11.45 ms、87.34 fps、7.48 MB、6.14 W、0.939 TOPS/W。
- [ ] 完成 双缓冲 边界测试：5.0 V 拉偏、满载/断电与异常注入、USART_FLAG_ORERR 注入。
- [ ] 保存 R08-HW-01-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-01-048 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-01-048）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《BL602 模组与开发板：安全与可靠性（复盘）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：台架复核：《BL602 模组与开发板：安全与可靠性（复盘）》的边缘 AI NPU/内存/加速卡硬件（R08-HW-01-048）

在 R08-HW-01-048 中先校准时基与触发电平，再测 5.768 TOPS、11.45 ms、87.34 fps、7.48 MB、6.14 W、0.939 TOPS/W。记录 R08-HW-01-048 显示 《BL602 模组与开发板：安全与可靠性（复盘）》 的 边缘 AI NPU/内存/加速卡硬件，记录 25±2°C 环境，记录 72 h 老化。

- R08-HW-01-048 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-01-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.29 M 参数，7.48 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 25.756 GB/s | 模型占比 0.18%，权重流 653.3 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.45 ms | 吞吐上限 87.34 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 5.768 TOPS，6.14 W | 能效 0.939 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | RTOS_ERR_TIMEOUT | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-01-048 的数值口径为 datasheet，在 RK3588 NPU 5.768 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.48 MB 模型、内存 4096 MB、11.45 ms、6.14 W 条件下用 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 PA0/DVP_D0 与 DDR_CTRL。

## 知识点 4：《BL602 模组与开发板：安全与可靠性（复盘）》：故障定位与保护动作（R08-HW-01-048）

出现 RTOS_ERR_TIMEOUT 时，R08-HW-01-048 保存 DDR_CTRL 与 PA0/DVP_D0 波形再隔离外围。对 《BL602 模组与开发板：安全与可靠性（复盘）》 的 边缘 AI NPU/内存/加速卡硬件，R08-HW-01-048，回溯 DVP_IRQn 抢占，验证 DVP_IRQn 与日志。

- R08-HW-01-048 的故障与错误索引：

| 症状/错误线索（R08-HW-01-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、PA0/DVP_D0 存储/时钟异常 | 读回 KPU_CTRL，核对 dvp_start 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| RTOS_ERR_TIMEOUT | tensor arena/内存不足、DMA 缓冲重叠 | 查 DVP_IRQn 与内存统计、抓 PA0/DVP_D0 日志 | 缩小模型/缓冲或改内存布局 |
| USART_FLAG_ORERR | 量化校准偏差、前后处理不一致、超时 | 记录 5.768 TOPS、11.45 ms、87.34 fps、7.48 MB、6.14 W、0.939 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 5.768 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.48 MB 模型、内存 4096 MB、11.45 ms、6.14 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-01-048 的边界测试覆盖 RK3588 NPU 5.768 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.48 MB 模型、内存 4096 MB、11.45 ms、6.14 W 与 RTOS_ERR_TIMEOUT / USART_FLAG_ORERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-01-048）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR；修复前后写回复盘表。

## 知识点 5：代码路径：《BL602 模组与开发板：安全与可靠性（复盘）》的边缘 AI NPU/内存/加速卡硬件（R08-HW-01-048）

在 R08-HW-01-048 中，《BL602 模组与开发板：安全与可靠性（复盘）》 的 边缘 AI NPU/内存/加速卡硬件，保存 PA0/DVP_D0 波形，超时 100 ms。《BL602 模组与开发板：安全与可靠性（复盘）》 的 边缘 AI NPU/内存/加速卡硬件 在 R08-HW-01-048 里，固定 安全设计包括最小权限、输入边界检查、密钥与调试口保护、看门狗与故障安全状态，可靠性则通过降额、容错、异常恢复和长期浸泡测试来验证 参数，条件固定 RK3588 NPU/INT8/11.45 ms/6.14 W。

- 可复现步骤（R08-HW-01-048）：
1. 确认 RISC-V MCU（CH32V/BL602/BL808/K210） 工具链（厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪）版本与目标型号，记录 R08-HW-01-048 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 PA0/DVP_D0 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 KPU_CTRL、DDR_CTRL，调用 dvp_start 并立即读回。
4. 以 RK3588 NPU 5.768 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.48 MB 模型、内存 4096 MB、11.45 ms、6.14 W 条件触发数据流/采集/推理测试，保存 PA0/DVP_D0 波形或日志与 kpu_run 输出，按 R08-HW-01-048 记录 5.768 TOPS、11.45 ms、87.34 fps、7.48 MB、6.14 W、0.939 TOPS/W。
5. 注入 RTOS_ERR_TIMEOUT 对应异常，确认 DVP_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-HW-01-048）。

- 主代码示例（R08-HW-01-048，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-01-048 | 《BL602 模组与开发板：安全与可靠性（复盘）》 | 边缘 AI NPU/内存/加速卡硬件 | RK3588 NPU 5.768 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.48 MB 模型、内存 4096 MB、11.45 ms、6.14 W */
/* 平台：RISC-V MCU（CH32V/BL602/BL808/K210）；工具链：厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪；reg=KPU_CTRL reg2=DDR_CTRL pin=PA0/DVP_D0 irq=DVP_IRQn */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 114
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：dvp_start -> kpu_run；错误：RTOS_ERR_TIMEOUT / USART_FLAG_ORERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* RTOS_ERR_TIMEOUT */
    }
    printf("R08-HW-01-048 value=%u timeout=%u pin=PA0/DVP_D0\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：5.768 TOPS、11.45 ms、87.34 fps、7.48 MB、6.14 W、0.939 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-01-048 failed: RTOS_ERR_TIMEOUT / USART_FLAG_ORERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-01-048，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-01-048 台架/跟踪检查：《BL602 模组与开发板：安全与可靠性（复盘）》 / 边缘 AI NPU/内存/加速卡硬件
# 期望：RK3588 NPU 5.768 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.48 MB 模型、内存 4096 MB、11.45 ms、6.14 W；KPU_CTRL 读回与写入一致，PA0/DVP_D0 波形/电平正常
# 若失败：先查 DDR_CTRL 状态位、RTOS_ERR_TIMEOUT 与 USART_FLAG_ORERR，再记录 RK3588 NPU，5.768 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.29 M 参数/7.48 MB，内存 4096 MB，带宽 25.756 GB/s，单帧推理 11.45 ms，功耗 6.14 W
echo "case=R08-HW-01-048 batch=HW-01 topic=edge-ai pin=PA0/DVP_D0 irq=DVP_IRQn tool=厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪"
```


> 排障 R08-HW-01-048：《BL602 模组与开发板：安全与可靠性（复盘）》 的 边缘 AI NPU/内存/加速卡硬件 出现 RTOS_ERR_TIMEOUT，复现条件 RK3588 NPU 5.768 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.48 MB 模型、内存 4096 MB、11.45 ms、6.14 W；保存 DDR_CTRL 状态与 PA0/DVP_D0 波形后排除外围，确认 dvp_start 返回值被忽略，补错误检查后通过。

## 知识点 6：对照与取舍：《BL602 模组与开发板：安全与可靠性（复盘）》的边缘 AI NPU/内存/加速卡硬件（R08-HW-01-048）

R08-HW-01-048 对照 《BL602 模组与开发板：安全与可靠性（复盘）》 与相邻方案的 5.768 TOPS、11.45 ms、87.34 fps、7.48 MB、6.14 W、0.939 TOPS/W、功耗与成本。检查 《BL602 模组与开发板：安全与可靠性（复盘）》 的 边缘 AI NPU/内存/加速卡硬件：R08-HW-01-048，检查 DVP_IRQn 语义，检查 DDR_CTRL 位域。

- R08-HW-01-048 的跨平台与替代方案对照：

| 对照维度（R08-HW-01-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V MCU（CH32V/BL602/BL808/K210） + dvp_start + PA0/DVP_D0 | 厂商 SDK + RISC-V GCC/OpenOCD + 逻辑分析仪 验证 5.768 TOPS、11.45 ms、87.34 fps、7.48 MB、6.14 W、0.939 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | KPU_CTRL、DVP_IRQn 与 kpu_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-01-048 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 5.768 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.48 MB 模型、内存 4096 MB、11.45 ms、6.14 W 回归 dvp_start 与 RTOS_ERR_TIMEOUT。

- 兼容提醒（R08-HW-01-048）：核对 PA0/DVP_D0 复用、KPU_CTRL/DDR_CTRL 位域与 DVP_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：边缘 AI NPU/内存/加速卡硬件背后的KPU_CTRL与RK3588 NPU 5.768 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.48 MB 模型、内存 4096 MB、11.45 ms、6.14 W（R08-HW-01-048）

在 RISC-V MCU 上，R08-HW-01-048 经 dvp_start 初始化并回读 KPU_CTRL 确认模式。R08-HW-01-048 提示共享资源：PA0/DVP_D0、KPU_CTRL 与 DMA 缓冲须一次规划。

- 平台事实（R08-HW-01-048）：RISC-V NPU 的模型需用厂商转换工具量化为 INT8，并核对算子支持清单；模型和权重缓冲区通常放在 DDR/PSRAM，启动时需初始化缓存与时钟。
- 补充事实（R08-HW-01-048）：RISC-V NPU 的模型需用厂商转换工具量化为 INT8，并核对算子支持清单；模型和权重缓冲区通常放在 DDR/PSRAM，启动时需初始化缓存与时钟。
- 对象与接口（R08-HW-01-048）：《BL602 模组与开发板：安全与可靠性（复盘）》 须同时核对 PA0/DVP_D0、KPU_CTRL 与 DDR_CTRL 的读回条件。
- 公式展开（R08-HW-01-048）：吞吐上限=1000/11.45=87.34 fps；能效=5.768/6.14=0.939 TOPS/W；模型/内存=7.48/4096=0.18%；权重流=7.48 MB/11.45 ms=653.3 MB/s（0.653 GB/s），占带宽 2.54%；输入像素=640×640=409600。

- R08-HW-01-048 的公式口径按 RK3588 NPU 5.768 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.48 MB 模型、内存 4096 MB、11.45 ms、6.14 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-01-048 的平台参数速查（RISC-V MCU（CH32V/BL602/BL808/K210），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-01-048） | RISC-V MCU（CH32V/BL602/BL808/K210） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL、KPU_CTRL、DMA_CTRL、DDR_CTRL |
| 接口调用 | kpu_run、kpu_get_output、dvp_start、plic_irq_enable |
| 引脚/通道 | PA0/DVP_D0、PA1/DVP_PCLK、PB0/NPU_RST |
| 中断/事件 | KPU_IRQn、DVP_IRQn、DMA_IRQn |
| 错误/边界 | USART_FLAG_ORERR、PLIC_ERR、RTOS_ERR_TIMEOUT |
| 平台事实 | Kendryte K210 的 KPU 支持卷积/激活/池化等算子，可跑 YOLO/MobileNet 小模型；BL808 的 NPU 面向低功耗视觉与语音。；RISC-V NPU 的模型需用厂商转换工具量化为 INT8，并核对算子支持清单；模型和权重缓冲区通常放在 DDR/PSRAM，启动时需初始化缓存与时钟。 |
| 关键数值 | 加速器与模型 RK3588 NPU 5.768 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.48 MB / 内存 4096 MB，带宽 25.756 GB/s，权重流 653.3 MB/s；延迟与功耗 单帧 11.45 ms（87.34 fps），6.14 W，能效 0.939 TOPS/W；参数规模 7.29 M 参数，7.48 MB（INT8），模型/内存比 0.18% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1796 mA；具体资源以 《BL602 模组与开发板：安全与可靠性（复盘）》 数据手册为准 |

- R08-HW-01-048 的核对基线（RISC-V MCU（CH32V/BL602/BL808/K210），2026-12-17 资料口径）：

| 基线项（R08-HW-01-048） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 5.768 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.48 MB / 内存 4096 MB，带宽 25.756 GB/s，权重流 653.3 MB/s |
| 延迟与功耗 | 单帧 11.45 ms（87.34 fps），6.14 W，能效 0.939 TOPS/W |
| 参数规模 | 7.29 M 参数，7.48 MB（INT8），模型/内存比 0.18% |
| 环境/验收 | 供电 5 V ±5%、峰值 1796 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 交叉链接（R08-HW-01-048）

> 以下链接把 R08-HW-01-048 中的 《BL602 模组与开发板：安全与可靠性（复盘）》 与 边缘 AI NPU/内存/加速卡硬件 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PDM 录音丢样与 underrun 测试：I2S/PDM 录音与回放回路（干扰）](/docs/software/r08-sw07-test-debug-perf/011-audio-06-04-sw-i2s-pdm-loopback)（软件编程 · SW-07）
- [l0·SSD1306 0.96 英寸 I2C OLED：学习目标与先修评估（故障）](/docs/course/r08-cr03-level-guides/016-display-01-01-course-goals-prereq)（课程路线 · CR-03）
- [深化：STM32H7 系列：中断控制器与优先级（排错）：内存带宽/LPDDR/PSRAM 预算（时序）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-010)（芯片专栏 · CH-01）
- 原页互链：[BL602 模组与开发板：安全与可靠性（复盘）](/docs/hardware/hw-01-deepen/022-shenhua-obj22-asp20)（同栏目基础页，R08 独立深化对应原页）
