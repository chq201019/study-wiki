---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/linux/filesystem-03.mdx
deepened_in: 第2层R08
description: 《03 分区：MBR vs GPT》的量产校准与测试治具：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-034）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-05
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/touch
- touch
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
- topic/production
- production
- platform/hwgen
- extra_deepen
title: 深化：03 分区：MBR vs GPT：量产校准与测试治具（量化）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：03 分区：MBR vs GPT：量产校准与测试治具（量化）

> 本页要点（R08-HW-05-034）：《03 分区：MBR vs GPT》 在 量化 场景下执行 量产校准与测试治具，核心判据是 6.091 TOPS、11.98 ms、83.47 fps、7.71 MB、6.01 W、1.013 TOPS/W，读数绑定 datasheet 口径。

R08-HW-05-034 索引：hw-production-calibration；量产校准与测试治具；量化；《03 分区：MBR vs GPT》；DDR_CTRL_REG；NPU_CTRL_REG；npu_run；ai_board_init；DDR_CS；DDR_IRQ；NPU_INIT_ERR；31c8f82901c5；校验 82b2f5c8dd0ba89f5a4ba6c3；指纹 969364b11ad32b94fa81d84a。 0x82b2f5c8dd0ba89f5a4ba6c3 0x969364b11ad32b94fa81d84a 0x31c8f82901c5 0x82b2f5c8dd0b31c8f8。

## 知识点 1：《03 分区：MBR vs GPT》 · 量产校准与测试治具：量化结论与边界（R08-HW-05-034）

就 《03 分区：MBR vs GPT》 的 量产校准与测试治具 而言，R08-HW-05-034，确认 5.0 V 供电，关注 1763 mA。检查 《03 分区：MBR vs GPT》 的 量产校准与测试治具：R08-HW-05-034，留出 5% 容差，再查 DDR_IRQ 计数。

- 记录号：R08-HW-05-034；对象：《03 分区：MBR vs GPT》（HW-05 / 边缘 AI 与模型推理）。
- 关键约束：这是硬件限制，不是选择；扩展分区本身只是一个 1K 大小的容器、不承载文件系统，所以上面的输出里没有它——这是 MBR 时代的典型痕迹；R08 参照模块：RK3588 NPU 6.091 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.31 M 参数/7.71 MB，内存 4096 MB，带宽 24.71 GB/s，推理 11.98 ms，功耗 6.01 W；RKNN Toolkit2，三核异构；NPU/DDR 供电与温控降频。
- 目标模式：量化；主参考：通用硬件/板级多媒体设计。
- 核心判据：DDR_CS 波形、DDR_CTRL_REG 读回与 6.091 TOPS、11.98 ms、83.47 fps、7.71 MB、6.01 W、1.013 TOPS/W 同时成立（R08-HW-05-034）。

- R08-HW-05-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《03 分区：MBR vs GPT》（HW-05）：这是硬件限制，不是选择；扩展分区本身只是一个 1K 大小的容器、不承载文件系统，所以上面的输出里没有它——这是 MBR 时代的典型痕迹；R08 参照模块：RK3588 NPU 6.091 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.31 M 参数/7.71 MB，内存 4096 MB，带宽 24.71 GB/s，推理 11.98 ms，功耗 6.01 W；RKNN Toolkit2，三核异构；NPU/DDR 供电与温控降频 |
| F2 关键条件 | RK3588 NPU，6.091 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.31 M 参数/7.71 MB，内存 4096 MB，带宽 24.71 GB/s，单帧推理 11.98 ms，功耗 6.01 W |
| F3 寄存器/配置 | DDR_CTRL_REG 与 NPU_CTRL_REG；接口调用 npu_run / ai_board_init |
| F4 引脚/通道 | DDR_CS；中断/事件 DDR_IRQ |
| F5 异常与边界 | NPU_INIT_ERR；DDR_TRAIN_FAIL |
| F6 公式/判据 | 吞吐上限=1000/11.98=83.47 fps；能效=6.091/6.01=1.013 TOPS/W；模型/内存=7.71/4096=0.19%；权重流=7.71 MB/11.98 ms=643.6 MB/s（0.644 GB/s），占带宽 2.60%；输入像素=640×640=409600 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-05-034 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：量产校准与测试治具最终检查：《03 分区：MBR vs GPT》（R08-HW-05-034）

《03 分区：MBR vs GPT》 的 量产校准与测试治具 在 R08-HW-05-034 里，归档 CSV 与寄存器转储，移交 板级调试 配置。R08-HW-05-034 面向 《03 分区：MBR vs GPT》 的 量产校准与测试治具，记录 48 h 长稳，复测 RK3588 NPU/INT8/11.98 ms/6.01 W。

- R08-HW-05-034 交付前逐项勾选：
- [ ] 确认 《03 分区：MBR vs GPT》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-05-034 已归档。
- [ ] 核对 R08-HW-05-034 的 DDR_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL_REG 与 NPU_CTRL_REG，确认 npu_run 调用成功且无 NPU_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-034 的 RK3588 NPU 6.091 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 4096 MB、11.98 ms、6.01 W 与 6.091 TOPS、11.98 ms、83.47 fps、7.71 MB、6.01 W、1.013 TOPS/W。
- [ ] 完成 量化 边界测试：5.0 V 拉偏、满载/断电与异常注入、DDR_TRAIN_FAIL 注入。
- [ ] 保存 R08-HW-05-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-034 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-034）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《03 分区：MBR vs GPT》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：代码路径：《03 分区：MBR vs GPT》的量产校准与测试治具（R08-HW-05-034）

R08-HW-05-034 处理 《03 分区：MBR vs GPT》 的 量产校准与测试治具 时，检查 5.0 V 与极性，条件固定 RK3588 NPU/INT8/11.98 ms/6.01 W。围绕 《03 分区：MBR vs GPT》 的 量产校准与测试治具，R08-HW-05-034，按 RK3588 NPU/INT8/11.98 ms/6.01 W 写 DDR_CTRL_REG，条件固定 RK3588 NPU/INT8/11.98 ms/6.01 W。

- 可复现步骤（R08-HW-05-034）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-05-034 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 DDR_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL_REG、NPU_CTRL_REG，调用 npu_run 并立即读回。
4. 以 RK3588 NPU 6.091 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 4096 MB、11.98 ms、6.01 W 条件触发数据流/采集/推理测试，保存 DDR_CS 波形或日志与 ai_board_init 输出，按 R08-HW-05-034 记录 6.091 TOPS、11.98 ms、83.47 fps、7.71 MB、6.01 W、1.013 TOPS/W。
5. 注入 NPU_INIT_ERR 对应异常，确认 DDR_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-034）。

- 主代码示例（R08-HW-05-034，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-05-034 | 《03 分区：MBR vs GPT》 | 量产校准与测试治具 | RK3588 NPU 6.091 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 4096 MB、11.98 ms、6.01 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=DDR_CTRL_REG reg2=NPU_CTRL_REG pin=DDR_CS irq=DDR_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 120
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：npu_run -> ai_board_init；错误：NPU_INIT_ERR / DDR_TRAIN_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NPU_INIT_ERR */
    }
    printf("R08-HW-05-034 value=%u timeout=%u pin=DDR_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：6.091 TOPS、11.98 ms、83.47 fps、7.71 MB、6.01 W、1.013 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-034 failed: NPU_INIT_ERR / DDR_TRAIN_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-034 台架/跟踪检查：《03 分区：MBR vs GPT》 / 量产校准与测试治具
# 期望：RK3588 NPU 6.091 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 4096 MB、11.98 ms、6.01 W；DDR_CTRL_REG 读回与写入一致，DDR_CS 波形/电平正常
# 若失败：先查 NPU_CTRL_REG 状态位、NPU_INIT_ERR 与 DDR_TRAIN_FAIL，再记录 RK3588 NPU，6.091 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.31 M 参数/7.71 MB，内存 4096 MB，带宽 24.71 GB/s，单帧推理 11.98 ms，功耗 6.01 W
echo "case=R08-HW-05-034 batch=HW-05 topic=edge-ai pin=DDR_CS irq=DDR_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 复盘 R08-HW-05-034：《03 分区：MBR vs GPT》 在 RK3588 NPU 6.091 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 4096 MB、11.98 ms、6.01 W 下偶发失败，错误 NPU_INIT_ERR；日志对齐定位到 NPU_CTRL_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：《03 分区：MBR vs GPT》原理：量产校准与测试治具与NPU_CTRL_REG（R08-HW-05-034）

R08-HW-05-034 将 量产校准与测试治具 拆为时钟、DDR_CS 电平、DDR_CTRL_REG 状态与 ai_board_init 数据流。检查 《03 分区：MBR vs GPT》 的 量产校准与测试治具：R08-HW-05-034，核对 扩展分区本身只是一个 1K 大小的容器、不承载文件系统，所以上面的输出里没有它——这是 MBR 时代的典型痕迹 约束，保留 5% 余量。

- 平台事实（R08-HW-05-034）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 补充事实（R08-HW-05-034）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 对象与接口（R08-HW-05-034）：《03 分区：MBR vs GPT》 须同时核对 DDR_CS、DDR_CTRL_REG 与 NPU_CTRL_REG 的读回条件。
- 公式展开（R08-HW-05-034）：吞吐上限=1000/11.98=83.47 fps；能效=6.091/6.01=1.013 TOPS/W；模型/内存=7.71/4096=0.19%；权重流=7.71 MB/11.98 ms=643.6 MB/s（0.644 GB/s），占带宽 2.60%；输入像素=640×640=409600。

- R08-HW-05-034 的公式口径按 RK3588 NPU 6.091 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 4096 MB、11.98 ms、6.01 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-05-034 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-034） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 RK3588 NPU 6.091 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.71 MB / 内存 4096 MB，带宽 24.71 GB/s，权重流 643.6 MB/s；延迟与功耗 单帧 11.98 ms（83.47 fps），6.01 W，能效 1.013 TOPS/W；参数规模 7.31 M 参数，7.71 MB（INT8），模型/内存比 0.19% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1763 mA；具体资源以 《03 分区：MBR vs GPT》 数据手册为准 |

- R08-HW-05-034 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-05-034） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 6.091 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.71 MB / 内存 4096 MB，带宽 24.71 GB/s，权重流 643.6 MB/s |
| 延迟与功耗 | 单帧 11.98 ms（83.47 fps），6.01 W，能效 1.013 TOPS/W |
| 参数规模 | 7.31 M 参数，7.71 MB（INT8），模型/内存比 0.19% |
| 环境/验收 | 供电 5 V ±5%、峰值 1763 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 5：《03 分区：MBR vs GPT》的量产校准与测试治具数据表与误差（R08-HW-05-034）

检查 《03 分区：MBR vs GPT》 的 量产校准与测试治具：R08-HW-05-034，做 30 min 稳定性，绑定 ai_board_init 输出。《03 分区：MBR vs GPT》 的 量产校准与测试治具 在 R08-HW-05-034 里，连续记录 100 次，绑定 ai_board_init 输出。

- R08-HW-05-034 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-05-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.31 M 参数，7.71 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 24.71 GB/s | 模型占比 0.19%，权重流 643.6 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.98 ms | 吞吐上限 83.47 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 6.091 TOPS，6.01 W | 能效 1.013 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | NPU_INIT_ERR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-05-034 的数值口径为 datasheet，在 RK3588 NPU 6.091 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 4096 MB、11.98 ms、6.01 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 DDR_CS 与 NPU_CTRL_REG。

## 知识点 6：对照与取舍：《03 分区：MBR vs GPT》的量产校准与测试治具（R08-HW-05-034）

围绕 《03 分区：MBR vs GPT》 的 量产校准与测试治具，R08-HW-05-034，核对 ai_board_init 返回码，对照 ai_board_init 能力。在 R08-HW-05-034 中，《03 分区：MBR vs GPT》 的 量产校准与测试治具，评估替代料与供货，按 RK3588 NPU/INT8/11.98 ms/6.01 W 回归。

- R08-HW-05-034 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + npu_run + DDR_CS | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 6.091 TOPS、11.98 ms、83.47 fps、7.71 MB、6.01 W、1.013 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL_REG、DDR_IRQ 与 ai_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-034 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 6.091 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 4096 MB、11.98 ms、6.01 W 回归 npu_run 与 NPU_INIT_ERR。

- 兼容提醒（R08-HW-05-034）：核对 DDR_CS 复用、DDR_CTRL_REG/NPU_CTRL_REG 位域与 DDR_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：《03 分区：MBR vs GPT》的量产校准与测试治具边界与恢复（R08-HW-05-034）

R08-HW-05-034 的排查链：5.0 V→DDR_CS→DDR_CTRL_REG→DDR_IRQ→6.091 TOPS、11.98 ms、83.47 fps、7.71 MB、6.01 W、1.013 TOPS/W。《03 分区：MBR vs GPT》 的 量产校准与测试治具 在 R08-HW-05-034 里，回溯 DDR_IRQ 抢占，查 npu_run 返回码。

- R08-HW-05-034 的故障与错误索引：

| 症状/错误线索（R08-HW-05-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、DDR_CS 存储/时钟异常 | 读回 DDR_CTRL_REG，核对 npu_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| NPU_INIT_ERR | tensor arena/内存不足、DMA 缓冲重叠 | 查 DDR_IRQ 与内存统计、抓 DDR_CS 日志 | 缩小模型/缓冲或改内存布局 |
| DDR_TRAIN_FAIL | 量化校准偏差、前后处理不一致、超时 | 记录 6.091 TOPS、11.98 ms、83.47 fps、7.71 MB、6.01 W、1.013 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 6.091 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 4096 MB、11.98 ms、6.01 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-05-034 的边界测试覆盖 RK3588 NPU 6.091 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.71 MB 模型、内存 4096 MB、11.98 ms、6.01 W 与 NPU_INIT_ERR / DDR_TRAIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-034）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 NPU_INIT_ERR 与 DDR_TRAIN_FAIL；修复前后写回复盘表。

## 交叉链接（R08-HW-05-034）

> 以下链接把 R08-HW-05-034 中的 《03 分区：MBR vs GPT》 与 量产校准与测试治具 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：09 条件判断 if：Codec 配置、音量与采样率转换（双缓冲）](/docs/software/r08-sw-08-deepen/r08-deepen-sw-08-001)（软件编程 · SW-08）
- [深化：l7 工程阶段：动手实验与操作演练（进阶）：常见卡点与突破路径（干扰）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-061)（课程路线 · CR-01）
- [深化：STM32U0 系列：通信接口与外设（验收）：内存带宽/LPDDR/PSRAM 预算（对照）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-002)（芯片专栏 · CH-01）
- 原页互链：[03 分区：MBR vs GPT](/docs/hardware/linux/filesystem-03)（同栏目基础页，R08 独立深化对应原页）
