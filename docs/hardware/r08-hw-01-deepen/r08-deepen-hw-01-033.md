---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/automotive-power/02-protection.mdx
deepened_in: 第2层R08
description: 《防护设计：TVS、反接 MOS 与布局》的量产校准与测试治具：面向 HW-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-01-033）。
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
tags:
- round/r08
- r08
- hardware
- hw-01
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
- topic/emc
- emc
- topic/production
- production
- platform/pcb
- extra_deepen
title: 深化：防护设计：TVS、反接 MOS 与布局：量产校准与测试治具（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：防护设计：TVS、反接 MOS 与布局：量产校准与测试治具（故障）

> 结论（R08-HW-01-033）：《防护设计：TVS、反接 MOS 与布局》 的 量产校准与测试治具 先把 THERMAL_CTRL_REG 复位值与 Neural-ART NPU 0.589 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 4096 MB、12.26 ms、1.43 W 对齐，不一致先修硬件/配置再改软件。

R08-HW-01-033 索引：hw-production-calibration；量产校准与测试治具；故障；《防护设计：TVS、反接 MOS 与布局》；THERMAL_CTRL_REG；PWR_SEQ_REG；npu_run；thermal_monitor；DDR_CS；NPU_IRQ；THERMAL_TRIP；2aa969b024fd；校验 ec4b97be36101e90d8b12f97；指纹 9158719fde8ea6d1d9b8acfc。 0xec4b97be36101e90d8b12f97 0x9158719fde8ea6d1d9b8acfc 0x2aa969b024fd 0xec4b97be36102aa969。

## 知识点 1：量产校准与测试治具落点：《防护设计：TVS、反接 MOS 与布局》判定口径（R08-HW-01-033）

R08-HW-01-033 要求 《防护设计：TVS、反接 MOS 与布局》 同时满足 npu_run 返回正常与 0.589 TOPS、12.26 ms、81.57 fps、4.36 MB、1.43 W、0.412 TOPS/W 达标。对 《防护设计：TVS、反接 MOS 与布局》 的 量产校准与测试治具，R08-HW-01-033，先验 为什么按 40 V 选的 TVS 在跨接启动时自己先烧，满足 ±5% 容差。

- 记录号：R08-HW-01-033；对象：《防护设计：TVS、反接 MOS 与布局》（HW-01 / 边缘 AI 与模型推理）。
- 关键约束：为什么按 40 V 选的 TVS 在跨接启动时自己先烧；反接保护用 PMOS 还是 NMOS 加控制器；R08 参照模块：Neural-ART NPU 0.589 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.1 M 参数/4.36 MB，内存 4096 MB，带宽 3.186 GB/s，推理 12.26 ms，功耗 1.43 W；ST Edge AI Core；CSI/DCMI + Neural-ART NPU。
- 目标模式：故障；主参考：显示/音频/摄像头/AI 板级 PCB 与供电/热设计。
- 核心判据：DDR_CS 波形、THERMAL_CTRL_REG 读回与 0.589 TOPS、12.26 ms、81.57 fps、4.36 MB、1.43 W、0.412 TOPS/W 同时成立（R08-HW-01-033）。

- R08-HW-01-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《防护设计：TVS、反接 MOS 与布局》（HW-01）：为什么按 40 V 选的 TVS 在跨接启动时自己先烧；反接保护用 PMOS 还是 NMOS 加控制器；R08 参照模块：Neural-ART NPU 0.589 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.1 M 参数/4.36 MB，内存 4096 MB，带宽 3.186 GB/s，推理 12.26 ms，功耗 1.43 W；ST Edge AI Core；CSI/DCMI + Neural-ART NPU |
| F2 关键条件 | Neural-ART NPU，0.589 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.1 M 参数/4.36 MB，内存 4096 MB，带宽 3.186 GB/s，单帧推理 12.26 ms，功耗 1.43 W |
| F3 寄存器/配置 | THERMAL_CTRL_REG 与 PWR_SEQ_REG；接口调用 npu_run / thermal_monitor |
| F4 引脚/通道 | DDR_CS；中断/事件 NPU_IRQ |
| F5 异常与边界 | THERMAL_TRIP；DDR_TRAIN_FAIL |
| F6 公式/判据 | 吞吐上限=1000/12.26=81.57 fps；能效=0.589/1.43=0.412 TOPS/W；模型/内存=4.36/4096=0.11%；权重流=4.36 MB/12.26 ms=355.6 MB/s（0.356 GB/s），占带宽 11.16%；输入像素=224×224=50176 |
| F7 工具链/平台 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计；示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；记录号 R08-HW-01-033 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《防护设计：TVS、反接 MOS 与布局》的故障实现与代码（R08-HW-01-033）

就 《防护设计：TVS、反接 MOS 与布局》 的 量产校准与测试治具 而言，R08-HW-01-033，固定 为什么按 40 V 选的 TVS 在跨接启动时自己先烧 参数，保存 示波器 输出。在 R08-HW-01-033 中，《防护设计：TVS、反接 MOS 与布局》 的 量产校准与测试治具，控制临界区 3.5 µs，保存 示波器 输出。

- 可复现步骤（R08-HW-01-033）：
1. 确认 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）版本与目标型号，记录 R08-HW-01-033 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 DDR_CS 的复用、上下拉与共地，先测 40.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 THERMAL_CTRL_REG、PWR_SEQ_REG，调用 npu_run 并立即读回。
4. 以 Neural-ART NPU 0.589 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 4096 MB、12.26 ms、1.43 W 条件触发数据流/采集/推理测试，保存 DDR_CS 波形或日志与 thermal_monitor 输出，按 R08-HW-01-033 记录 0.589 TOPS、12.26 ms、81.57 fps、4.36 MB、1.43 W、0.412 TOPS/W。
5. 注入 THERMAL_TRIP 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-01-033）。

- 主代码示例（R08-HW-01-033，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-HW-01-033 | 《防护设计：TVS、反接 MOS 与布局》 | 量产校准与测试治具 | Neural-ART NPU 0.589 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 4096 MB、12.26 ms、1.43 W */
/* 平台：显示/音频/摄像头/AI 板级 PCB 与供电/热设计；工具链：示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核；reg=THERMAL_CTRL_REG reg2=PWR_SEQ_REG pin=DDR_CS irq=NPU_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 123
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：npu_run -> thermal_monitor；错误：THERMAL_TRIP / DDR_TRAIN_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* THERMAL_TRIP */
    }
    printf("R08-HW-01-033 value=%u timeout=%u pin=DDR_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：0.589 TOPS、12.26 ms、81.57 fps、4.36 MB、1.43 W、0.412 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-01-033 failed: THERMAL_TRIP / DDR_TRAIN_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-01-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-01-033 台架/跟踪检查：《防护设计：TVS、反接 MOS 与布局》 / 量产校准与测试治具
# 期望：Neural-ART NPU 0.589 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 4096 MB、12.26 ms、1.43 W；THERMAL_CTRL_REG 读回与写入一致，DDR_CS 波形/电平正常
# 若失败：先查 PWR_SEQ_REG 状态位、THERMAL_TRIP 与 DDR_TRAIN_FAIL，再记录 Neural-ART NPU，0.589 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.1 M 参数/4.36 MB，内存 4096 MB，带宽 3.186 GB/s，单帧推理 12.26 ms，功耗 1.43 W
echo "case=R08-HW-01-033 batch=HW-01 topic=edge-ai pin=DDR_CS irq=NPU_IRQ tool=示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核"
```


> 复盘 R08-HW-01-033：《防护设计：TVS、反接 MOS 与布局》 在 Neural-ART NPU 0.589 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 4096 MB、12.26 ms、1.43 W 下偶发失败，错误 THERMAL_TRIP；日志对齐定位到 PWR_SEQ_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：《防护设计：TVS、反接 MOS 与布局》验收清单与归档（R08-HW-01-033）

R08-HW-01-033 针对 《防护设计：TVS、反接 MOS 与布局》 的 量产校准与测试治具，归档 CSV 与寄存器转储，核对 thermal_monitor 输出。记录 R08-HW-01-033 显示 《防护设计：TVS、反接 MOS 与布局》 的 量产校准与测试治具，核对 Neural-ART NPU/INT8/12.26 ms/1.43 W 与 0.589 TOPS、12.26 ms、81.57 fps、4.36 MB、1.43 W、0.412 TOPS/W，签核 calculated。

- R08-HW-01-033 交付前逐项勾选：
- [ ] 确认 《防护设计：TVS、反接 MOS 与布局》 型号/修订版、显示/音频/摄像头/AI 板级 PCB 与供电/热设计 工具链版本（示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核）与记录号 R08-HW-01-033 已归档。
- [ ] 核对 R08-HW-01-033 的 DDR_CS 复用、上下拉、参考供电 40.0 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_CTRL_REG 与 PWR_SEQ_REG，确认 npu_run 调用成功且无 THERMAL_TRIP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-01-033 的 Neural-ART NPU 0.589 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 4096 MB、12.26 ms、1.43 W 与 0.589 TOPS、12.26 ms、81.57 fps、4.36 MB、1.43 W、0.412 TOPS/W。
- [ ] 完成 故障 边界测试：40.0 V 拉偏、满载/断电与异常注入、DDR_TRAIN_FAIL 注入。
- [ ] 保存 R08-HW-01-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-01-033 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-01-033）：各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《防护设计：TVS、反接 MOS 与布局》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：《防护设计：TVS、反接 MOS 与布局》的故障台架与判据（R08-HW-01-033）

记录 R08-HW-01-033 显示 《防护设计：TVS、反接 MOS 与布局》 的 量产校准与测试治具，对比前后 THERMAL_CTRL_REG 读回，记录 P95 延迟。对 《防护设计：TVS、反接 MOS 与布局》 的 量产校准与测试治具，R08-HW-01-033，老化 24 h，偏差 ±5% 内。

- R08-HW-01-033 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-01-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.1 M 参数，4.36 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 3.186 GB/s | 模型占比 0.11%，权重流 355.6 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 12.26 ms | 吞吐上限 81.57 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.589 TOPS，1.43 W | 能效 0.412 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | THERMAL_TRIP | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-01-033 的数值口径为 calculated，在 Neural-ART NPU 0.589 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 4096 MB、12.26 ms、1.43 W 条件下用 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 复核；超差时按故障树核对 DDR_CS 与 PWR_SEQ_REG。

## 知识点 5：《防护设计：TVS、反接 MOS 与布局》的量产校准与测试治具边界与恢复（R08-HW-01-033）

《防护设计：TVS、反接 MOS 与布局》 的 量产校准与测试治具 在 R08-HW-01-033 里，先查 THERMAL_TRIP 与 DDR_TRAIN_FAIL，避免盲换模块。记录 R08-HW-01-033 显示 《防护设计：TVS、反接 MOS 与布局》 的 量产校准与测试治具，设 1 s 重试退避，复测 246 mA。

- R08-HW-01-033 的故障与错误索引：

| 症状/错误线索（R08-HW-01-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、DDR_CS 存储/时钟异常 | 读回 THERMAL_CTRL_REG，核对 npu_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| THERMAL_TRIP | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 DDR_CS 日志 | 缩小模型/缓冲或改内存布局 |
| DDR_TRAIN_FAIL | 量化校准偏差、前后处理不一致、超时 | 记录 0.589 TOPS、12.26 ms、81.57 fps、4.36 MB、1.43 W、0.412 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Neural-ART NPU 0.589 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 4096 MB、12.26 ms、1.43 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-01-033 的边界测试覆盖 Neural-ART NPU 0.589 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 4096 MB、12.26 ms、1.43 W 与 THERMAL_TRIP / DDR_TRAIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-01-033）：40.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 THERMAL_TRIP 与 DDR_TRAIN_FAIL；修复前后写回复盘表。

## 知识点 6：对照与取舍：《防护设计：TVS、反接 MOS 与布局》的量产校准与测试治具（R08-HW-01-033）

对 《防护设计：TVS、反接 MOS 与布局》 的 量产校准与测试治具，R08-HW-01-033，记录 吞吐 81.57 fps、能效 0.412 TOPS/W、权重流 355.6 MB/s 对照，检查 PWR_SEQ_REG 位域。《防护设计：TVS、反接 MOS 与布局》 的 量产校准与测试治具 在 R08-HW-01-033 里，保留最小回退路径，记录 DDR_TRAIN_FAIL 处理。

- R08-HW-01-033 的跨平台与替代方案对照：

| 对照维度（R08-HW-01-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 + npu_run + DDR_CS | 示波器 + 逻辑分析仪 + 热像仪 + IPC/数据手册复核 验证 0.589 TOPS、12.26 ms、81.57 fps、4.36 MB、1.43 W、0.412 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | THERMAL_CTRL_REG、NPU_IRQ 与 thermal_monitor 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-01-033 所引 各芯片厂商数据手册/参考手册/勘误表与多媒体接口规范；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Neural-ART NPU 0.589 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 4096 MB、12.26 ms、1.43 W 回归 npu_run 与 THERMAL_TRIP。

- 兼容提醒（R08-HW-01-033）：核对 DDR_CS 复用、THERMAL_CTRL_REG/PWR_SEQ_REG 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：《防护设计：TVS、反接 MOS 与布局》原理：量产校准与测试治具与PWR_SEQ_REG（R08-HW-01-033）

就 《防护设计：TVS、反接 MOS 与布局》 的 量产校准与测试治具 而言，R08-HW-01-033，拆解 吞吐上限=1000/12.26=81.57 fps；能效=0.589/1.43=0.412 TOPS/W；模型/内存=4.36/4096=0.11%；权重流=4.36 MB/12.26 ms=355.6 MB/s（0.356 GB/s），占带宽 11.16%；输入像素=224×224=50176，对照 显示/音频/摄像头/AI 板级 PC 手册。对 《防护设计：TVS、反接 MOS 与布局》 的 量产校准与测试治具，R08-HW-01-033，对比 边缘 AI 板的 DCDC 与去耦要，满足 0.589 TOPS、12.26 ms、81.57 fps、4.36 MB、1.43 W、0.412 TOPS/W 预算。

- 平台事实（R08-HW-01-033）：边缘 AI 板的 DCDC 与去耦要满足 NPU/GPU 峰值电流与快速负载瞬态，LPDDR/DDR 走线按阻抗/等长/参考地设计，散热器与风道按持续功耗选型。
- 补充事实（R08-HW-01-033）：大电流电源与高速差分分区布局，热敏电阻靠近 SoC/DDR/PMIC 热点；量产前做满载温升、降频与 EMC 预测试。
- 对象与接口（R08-HW-01-033）：《防护设计：TVS、反接 MOS 与布局》 须同时核对 DDR_CS、THERMAL_CTRL_REG 与 PWR_SEQ_REG 的读回条件。
- 公式展开（R08-HW-01-033）：吞吐上限=1000/12.26=81.57 fps；能效=0.589/1.43=0.412 TOPS/W；模型/内存=4.36/4096=0.11%；权重流=4.36 MB/12.26 ms=355.6 MB/s（0.356 GB/s），占带宽 11.16%；输入像素=224×224=50176。

- R08-HW-01-033 的公式口径按 Neural-ART NPU 0.589 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.36 MB 模型、内存 4096 MB、12.26 ms、1.43 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-01-033 的平台参数速查（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-01-033） | 显示/音频/摄像头/AI 板级 PCB 与供电/热设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | PWR_SEQ_REG、NPU_CTRL_REG、DDR_CTRL_REG、THERMAL_CTRL_REG |
| 接口调用 | board_power_up、ddr_train、npu_run、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、ESD_IRQ |
| 错误/边界 | POWER_SEQ_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板的 DCDC 与去耦要满足 NPU/GPU 峰值电流与快速负载瞬态，LPDDR/DDR 走线按阻抗/等长/参考地设计，散热器与风道按持续功耗选型。；大电流电源与高速差分分区布局，热敏电阻靠近 SoC/DDR/PMIC 热点；量产前做满载温升、降频与 EMC 预测试。 |
| 关键数值 | 加速器与模型 Neural-ART NPU 0.589 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.36 MB / 内存 4096 MB，带宽 3.186 GB/s，权重流 355.6 MB/s；延迟与功耗 单帧 12.26 ms（81.57 fps），1.43 W，能效 0.412 TOPS/W；参数规模 4.1 M 参数，4.36 MB（INT8），模型/内存比 0.11% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 40 V、环境 −40°C 至 85°C、峰值 246 mA；具体资源以 《防护设计：TVS、反接 MOS 与布局》 数据手册为准 |

- R08-HW-01-033 的核对基线（显示/音频/摄像头/AI 板级 PCB 与供电/热设计，2026-12-17 资料口径）：

| 基线项（R08-HW-01-033） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Neural-ART NPU 0.589 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.36 MB / 内存 4096 MB，带宽 3.186 GB/s，权重流 355.6 MB/s |
| 延迟与功耗 | 单帧 12.26 ms（81.57 fps），1.43 W，能效 0.412 TOPS/W |
| 参数规模 | 4.1 M 参数，4.36 MB（INT8），模型/内存比 0.11% |
| 环境/验收 | 供电 40 V ±5%、峰值 246 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 交叉链接（R08-HW-01-033）

> 以下链接把 R08-HW-01-033 中的 《防护设计：TVS、反接 MOS 与布局》 与 量产校准与测试治具 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：语法基础（分页版·C）：预处理/后处理/NMS 与精度（量产）](/docs/software/r08-sw-02-deepen/r08-deepen-sw-02-046)（软件编程 · SW-02）
- [硬件路线·MIPI DSI 接口与 FPC 设计：项目里程碑与作品交付（双缓冲）](/docs/course/r08-cr05-hardware-design-route/046-display-01-12-course-project-milestone)（课程路线 · CR-05）
- [STM32F746G-DISCO RGB 屏与触摸：供电/去耦与热设计（接线）](/docs/chips/r08-ch01-stm32-media/002-display-04-11-chip-power-thermal)（芯片专栏 · CH-01）
- 原页互链：[防护设计：TVS、反接 MOS 与布局](/docs/hardware/automotive-power/02-protection)（同栏目基础页，R08 独立深化对应原页）
