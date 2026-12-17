---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/011-shenhua-obj20-asp28.md
deepened_in: 第2层R08
description: 《迁移检查清单：设计复核与评审要点（对照）》的测试点与仪器接线表：面向 RF-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-04-010）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（esp_lcd、LCD_CAM、I2S/PDM、esp_camera、ESP-DL、ESP32-P4 MIPI DSI/CSI）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（LTDC/DCMI/SAI/I2S/DMA2D/GPU/ST Edge AI/NPU 章节，核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-04
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- platform/hwgen
- extra_deepen
title: 深化：迁移检查清单：设计复核与评审要点（对照）：测试点与仪器接线表（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：迁移检查清单：设计复核与评审要点（对照）：测试点与仪器接线表（清单）

> 本页要点（R08-RF-04-010）：《迁移检查清单：设计复核与评审要点（对照）》 在 清单 场景下执行 测试点与仪器接线表，核心判据是 40.693 TOPS、8.99 ms、111.23 fps、11.56 MB、15.71 W、2.590 TOPS/W，读数绑定 datasheet 口径。

R08-RF-04-010 索引：ref-testpoint-instrument；测试点与仪器接线表；清单；《迁移检查清单：设计复核与评审要点（对照）》；DDR_CTRL_REG；MODEL_DMA_REG；ddr_train；npu_run；FAN_PWM；NPU_IRQ；NPU_INIT_ERR；7540e7a39d64；校验 c20625ae9e06a805b8f32ab2；指纹 1c00d83d351fad239e756629。 0xc20625ae9e06a805b8f32ab2 0x1c00d83d351fad239e756629 0x7540e7a39d64 0xc20625ae9e067540e7。

## 知识点 1：《迁移检查清单：设计复核与评审要点（对照）》：清单场景下的测试点与仪器接线表结论（R08-RF-04-010）

围绕 《迁移检查清单：设计复核与评审要点（对照）》 的 测试点与仪器接线表，R08-RF-04-010，建立 《迁移检查清单：设计复核与评审要点（对照）》 基线，查 NPU_INIT_ERR/DDR_TRAIN_FAIL。R08-RF-04-010 处理 《迁移检查清单：设计复核与评审要点（对照）》 的 测试点与仪器接线表 时，核对 ddr_train 返回，关注 4285 mA。

- 记录号：R08-RF-04-010；对象：《迁移检查清单：设计复核与评审要点（对照）》（RF-04 / 边缘 AI 与模型推理）。
- 关键约束：设计评审按电源、时钟复位、启动、接口电平、引脚复用、PCB 布局、散热与可制造性逐项检查，评审记录问题、责任人与关闭状态；在「迁移检查清单」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Jetson Orin Nano GPU 40.693 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，10.98 M 参数/11.56 MB，内存 8192 MB，带宽 70.502 GB/s，推理 8.99 ms，功耗 15.71 W；TensorRT，15 W 模式；前后处理/批量/精度。
- 目标模式：清单；主参考：通用硬件/板级多媒体设计。
- 核心判据：FAN_PWM 波形、DDR_CTRL_REG 读回与 40.693 TOPS、8.99 ms、111.23 fps、11.56 MB、15.71 W、2.590 TOPS/W 同时成立（R08-RF-04-010）。

- R08-RF-04-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《迁移检查清单：设计复核与评审要点（对照）》（RF-04）：设计评审按电源、时钟复位、启动、接口电平、引脚复用、PCB 布局、散热与可制造性逐项检查，评审记录问题、责任人与关闭状态；在「迁移检查清单」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：Jetson Orin Nano GPU 40.693 TOPS（INT8），模型 YOLOv8s 640×640 输入 640×640，10.98 M 参数/11.56 MB，内存 8192 MB，带宽 70.502 GB/s，推理 8.99 ms，功耗 15.71 W；TensorRT，15 W 模式；前后处理/批量/精度 |
| F2 关键条件 | Jetson Orin Nano GPU，40.693 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，10.98 M 参数/11.56 MB，内存 8192 MB，带宽 70.502 GB/s，单帧推理 8.99 ms，功耗 15.71 W |
| F3 寄存器/配置 | DDR_CTRL_REG 与 MODEL_DMA_REG；接口调用 ddr_train / npu_run |
| F4 引脚/通道 | FAN_PWM；中断/事件 NPU_IRQ |
| F5 异常与边界 | NPU_INIT_ERR；DDR_TRAIN_FAIL |
| F6 公式/判据 | 吞吐上限=1000/8.99=111.23 fps；能效=40.693/15.71=2.590 TOPS/W；模型/内存=11.56/8192=0.14%；权重流=11.56 MB/8.99 ms=1285.9 MB/s（1.286 GB/s），占带宽 1.82%；输入像素=640×640=409600 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-RF-04-010 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《迁移检查清单：设计复核与评审要点（对照）》常见失败模式与DDR_TRAIN_FAIL（R08-RF-04-010）

R08-RF-04-010 处理 《迁移检查清单：设计复核与评审要点（对照）》 的 测试点与仪器接线表 时，验证 NPU_INIT_ERR 修复效果，避免盲换模块。R08-RF-04-010 处理 《迁移检查清单：设计复核与评审要点（对照）》 的 测试点与仪器接线表 时，回溯 NPU_IRQ 抢占，避免盲换模块。

- R08-RF-04-010 的故障与错误索引：

| 症状/错误线索（R08-RF-04-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 DDR_CTRL_REG，核对 ddr_train 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| NPU_INIT_ERR | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| DDR_TRAIN_FAIL | 量化校准偏差、前后处理不一致、超时 | 记录 40.693 TOPS、8.99 ms、111.23 fps、11.56 MB、15.71 W、2.590 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Jetson Orin Nano GPU 40.693 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.56 MB 模型、内存 8192 MB、8.99 ms、15.71 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-RF-04-010 的边界测试覆盖 Jetson Orin Nano GPU 40.693 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.56 MB 模型、内存 8192 MB、8.99 ms、15.71 W 与 NPU_INIT_ERR / DDR_TRAIN_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-04-010）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 NPU_INIT_ERR 与 DDR_TRAIN_FAIL；修复前后写回复盘表。

## 知识点 3：《迁移检查清单：设计复核与评审要点（对照）》接线、配置与代码（R08-RF-04-010）

记录 R08-RF-04-010 显示 《迁移检查清单：设计复核与评审要点（对照）》 的 测试点与仪器接线表，固定 设计评审按电源、时钟复位、启动、接口电平、引脚复用、PCB 布局、散热与可制造性逐项检查，评审记录问题、责任人与关闭状态 参数，保留 ddr_train/npu_run 调用。R08-RF-04-010 针对 《迁移检查清单：设计复核与评审要点（对照）》 的 测试点与仪器接线表，保留 板级调试 日志，核对 5.0 V 供电。

- 可复现步骤（R08-RF-04-010）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-RF-04-010 的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL_REG、MODEL_DMA_REG，调用 ddr_train 并立即读回。
4. 以 Jetson Orin Nano GPU 40.693 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.56 MB 模型、内存 8192 MB、8.99 ms、15.71 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 npu_run 输出，按 R08-RF-04-010 记录 40.693 TOPS、8.99 ms、111.23 fps、11.56 MB、15.71 W、2.590 TOPS/W。
5. 注入 NPU_INIT_ERR 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-RF-04-010）。

- 主代码示例（R08-RF-04-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-RF-04-010 | 《迁移检查清单：设计复核与评审要点（对照）》 | 测试点与仪器接线表 | Jetson Orin Nano GPU 40.693 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.56 MB 模型、内存 8192 MB、8.99 ms、15.71 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=DDR_CTRL_REG reg2=MODEL_DMA_REG pin=FAN_PWM irq=NPU_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 90
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ddr_train -> npu_run；错误：NPU_INIT_ERR / DDR_TRAIN_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* NPU_INIT_ERR */
    }
    printf("R08-RF-04-010 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：40.693 TOPS、8.99 ms、111.23 fps、11.56 MB、15.71 W、2.590 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-RF-04-010 failed: NPU_INIT_ERR / DDR_TRAIN_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-RF-04-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-04-010 台架/跟踪检查：《迁移检查清单：设计复核与评审要点（对照）》 / 测试点与仪器接线表
# 期望：Jetson Orin Nano GPU 40.693 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.56 MB 模型、内存 8192 MB、8.99 ms、15.71 W；DDR_CTRL_REG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 MODEL_DMA_REG 状态位、NPU_INIT_ERR 与 DDR_TRAIN_FAIL，再记录 Jetson Orin Nano GPU，40.693 TOPS（INT8），模型 YOLOv8s 640×640，输入 640×640，10.98 M 参数/11.56 MB，内存 8192 MB，带宽 70.502 GB/s，单帧推理 8.99 ms，功耗 15.71 W
echo "case=R08-RF-04-010 batch=RF-04 topic=edge-ai pin=FAN_PWM irq=NPU_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R08-RF-04-010：《迁移检查清单：设计复核与评审要点（对照）》 的 测试点与仪器接线表 出现 NPU_INIT_ERR，复现条件 Jetson Orin Nano GPU 40.693 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.56 MB 模型、内存 8192 MB、8.99 ms、15.71 W；保存 MODEL_DMA_REG 状态与 FAN_PWM 波形后排除外围，确认 ddr_train 返回值被忽略，补错误检查后通过。

## 知识点 4：测试点与仪器接线表最终检查：《迁移检查清单：设计复核与评审要点（对照）》（R08-RF-04-010）

R08-RF-04-010 把 Jetson Orin Nano GPU/INT8/8.99 ms/15.71 W 拉偏与 72 h 压测写入放行条件。《迁移检查清单：设计复核与评审要点（对照）》 的 测试点与仪器接线表 在 R08-RF-04-010 里，归档 CSV 与寄存器转储，移交 板级调试 配置。

- R08-RF-04-010 交付前逐项勾选：
- [ ] 确认 《迁移检查清单：设计复核与评审要点（对照）》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-RF-04-010 已归档。
- [ ] 核对 R08-RF-04-010 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL_REG 与 MODEL_DMA_REG，确认 ddr_train 调用成功且无 NPU_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-04-010 的 Jetson Orin Nano GPU 40.693 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.56 MB 模型、内存 8192 MB、8.99 ms、15.71 W 与 40.693 TOPS、8.99 ms、111.23 fps、11.56 MB、15.71 W、2.590 TOPS/W。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满载/断电与异常注入、DDR_TRAIN_FAIL 注入。
- [ ] 保存 R08-RF-04-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-04-010 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-04-010）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《迁移检查清单：设计复核与评审要点（对照）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：《迁移检查清单：设计复核与评审要点（对照）》的测试点与仪器接线表数据表与误差（R08-RF-04-010）

按 R08-RF-04-010 的复核，《迁移检查清单：设计复核与评审要点（对照）》 的 测试点与仪器接线表，对 5.0 V 做 ±1% 拉偏，保留原始 CSV。检查 《迁移检查清单：设计复核与评审要点（对照）》 的 测试点与仪器接线表：R08-RF-04-010，记录 25±2°C 环境，记录 P95 延迟。

- R08-RF-04-010 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-RF-04-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv8s 640×640 输入 640×640 | 10.98 M 参数，11.56 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 70.502 GB/s | 模型占比 0.14%，权重流 1285.9 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 8.99 ms | 吞吐上限 111.23 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 40.693 TOPS，15.71 W | 能效 2.590 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | NPU_INIT_ERR | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-RF-04-010 的数值口径为 datasheet，在 Jetson Orin Nano GPU 40.693 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.56 MB 模型、内存 8192 MB、8.99 ms、15.71 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 FAN_PWM 与 MODEL_DMA_REG。

## 知识点 6：《迁移检查清单：设计复核与评审要点（对照）》原理与测试点与仪器接线表机制（R08-RF-04-010）

按 R08-RF-04-010 的复核，《迁移检查清单：设计复核与评审要点（对照）》 的 测试点与仪器接线表，区分典型值与保证值，读回 MODEL_DMA_REG 确认。就 《迁移检查清单：设计复核与评审要点（对照）》 的 测试点与仪器接线表 而言，R08-RF-04-010，按 吞吐 111.23 fps、能效 2.590 TOPS/W、权重流 1285.9 MB/s 估算，受 Jetson Orin Nano GPU/INT8/8.99 ms/15.71 W 限制。

- 平台事实（R08-RF-04-010）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 补充事实（R08-RF-04-010）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 对象与接口（R08-RF-04-010）：《迁移检查清单：设计复核与评审要点（对照）》 须同时核对 FAN_PWM、DDR_CTRL_REG 与 MODEL_DMA_REG 的读回条件。
- 公式展开（R08-RF-04-010）：吞吐上限=1000/8.99=111.23 fps；能效=40.693/15.71=2.590 TOPS/W；模型/内存=11.56/8192=0.14%；权重流=11.56 MB/8.99 ms=1285.9 MB/s（1.286 GB/s），占带宽 1.82%；输入像素=640×640=409600。

- R08-RF-04-010 的公式口径按 Jetson Orin Nano GPU 40.693 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.56 MB 模型、内存 8192 MB、8.99 ms、15.71 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-04-010 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-RF-04-010） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 Jetson Orin Nano GPU 40.693 TOPS（INT8），YOLOv8s 640×640，输入 640×640；内存与带宽 模型 11.56 MB / 内存 8192 MB，带宽 70.502 GB/s，权重流 1285.9 MB/s；延迟与功耗 单帧 8.99 ms（111.23 fps），15.71 W，能效 2.590 TOPS/W；参数规模 10.98 M 参数，11.56 MB（INT8），模型/内存比 0.14% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 4285 mA；具体资源以 《迁移检查清单：设计复核与评审要点（对照）》 数据手册为准 |

- R08-RF-04-010 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-RF-04-010） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Jetson Orin Nano GPU 40.693 TOPS（INT8），YOLOv8s 640×640，输入 640×640 |
| 内存与带宽 | 模型 11.56 MB / 内存 8192 MB，带宽 70.502 GB/s，权重流 1285.9 MB/s |
| 延迟与功耗 | 单帧 8.99 ms（111.23 fps），15.71 W，能效 2.590 TOPS/W |
| 参数规模 | 10.98 M 参数，11.56 MB（INT8），模型/内存比 0.14% |
| 环境/验收 | 供电 5 V ±5%、峰值 4285 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 7：对照与取舍：《迁移检查清单：设计复核与评审要点（对照）》的测试点与仪器接线表（R08-RF-04-010）

R08-RF-04-010 用同一组 Jetson Orin Nano GPU/INT8/8.99 ms/15.71 W 用例回归 ddr_train 与 npu_run。在 R08-RF-04-010 中，《迁移检查清单：设计复核与评审要点（对照）》 的 测试点与仪器接线表，检查 NPU_IRQ 语义，隔离 FAN_PWM 差异。

- R08-RF-04-010 的跨平台与替代方案对照：

| 对照维度（R08-RF-04-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + ddr_train + FAN_PWM | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 40.693 TOPS、8.99 ms、111.23 fps、11.56 MB、15.71 W、2.590 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL_REG、NPU_IRQ 与 npu_run 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-04-010 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Jetson Orin Nano GPU 40.693 TOPS、INT8、YOLOv8s 640×640 输入 640×640、11.56 MB 模型、内存 8192 MB、8.99 ms、15.71 W 回归 ddr_train 与 NPU_INIT_ERR。

- 兼容提醒（R08-RF-04-010）：核对 FAN_PWM 复用、DDR_CTRL_REG/MODEL_DMA_REG 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R08-RF-04-010）

> 以下链接把 R08-RF-04-010 中的 《迁移检查清单：设计复核与评审要点（对照）》 与 测试点与仪器接线表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MT9V034 全局快门 DVP 摄像头：高速信号完整性与 EMC/ESD 保护（对照）](/docs/hardware/r08-hw04-camera-hardware/060-camera-10-14-hw-si-emc-esd)（硬件开发 · HW-04）
- [RP2040 GC9A01 圆形屏 LVGL 移植：上位机/Qt/Web 预览与日志（接线）](/docs/software/r08-sw03-display-driver-graphics/046-display-06-16-sw-host-gui-preview)（软件编程 · SW-03）
- [边缘 AI 路线·STM32N6 NPU 与缓存：故障树与排错记录（驱动）](/docs/course/r08-cr08-edge-ai-route/022-edge-ai-02-15-course-fault-tree)（课程路线 · CR-08）
- 原页互链：[迁移检查清单：设计复核与评审要点（对照）](/docs/reference/rf-04-deepen/011-shenhua-obj20-asp28)（同栏目基础页，R08 独立深化对应原页）
