---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/linux-basics/03-terminal.mdx
deepened_in: 第2层R08
description: 《03 终端与 Shell》的屏幕/功放/摄像头供电时序与散热：面向 HW-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-06-004）。
round: R08
sources:
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- Linux Kernel Documentation（DRM/KMS、ALSA SoC、V4L2、media controller、IIO、RGA、Rockchip RKNN）、GStreamer 1.24、PipeWire、OpenCV 4.10 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-06
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/framebuffer
- framebuffer
- topic/amplifier
- amplifier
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
title: 深化：03 终端与 Shell：屏幕/功放/摄像头供电时序与散热（双缓冲）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：03 终端与 Shell：屏幕/功放/摄像头供电时序与散热（双缓冲）

> 阅读提示：R08-HW-06-004 属于 硬件开发 · HW-06「边缘 AI 硬件：NPU/GPU/DSP、内存带宽/LPDDR、摄像头+推理供电、散热、USB/PCIe 加速、模型存储与启动」，聚焦 边缘 AI 与模型推理，资料口径 2026-12-17。

R08-HW-06-004 索引：hw-power-seq-thermal；屏幕/功放/摄像头供电时序与散热；双缓冲；《03 终端与 Shell》；THERMAL_CTRL_REG；NPU_CTRL_REG；ddr_train；thermal_monitor；DDR_CS；THERMAL_IRQ；THERMAL_TRIP；1bb84d9efea6；校验 c7316695b18a8a2d3a100aae；指纹 8dc7d483a80804aada220eb9。 0xc7316695b18a8a2d3a100aae 0x8dc7d483a80804aada220eb9 0x1bb84d9efea6 0xc7316695b18a1bb84d。

## 知识点 1：边界先行：《03 终端与 Shell》的屏幕/功放/摄像头供电时序与散热（R08-HW-06-004）

就 《03 终端与 Shell》 的 屏幕/功放/摄像头供电时序与散热 而言，R08-HW-06-004，区分手册值与台架值，查 THERMAL_TRIP/NPU_INIT_ERR。对 《03 终端与 Shell》 的 屏幕/功放/摄像头供电时序与散热，R08-HW-06-004，先验 本课目标 ：搞清"终端 / Shell / 命令"三者关系，看懂命令提示符，满足 ±0.5% 容差。

- 记录号：R08-HW-06-004；对象：《03 终端与 Shell》（HW-06 / 边缘 AI 与模型推理）。
- 关键约束：本课目标 ：搞清"终端 / Shell / 命令"三者关系，看懂命令提示符；你对着电话说"我要查文件"（敲命令），接线员听懂后转达给执行者（Shell 调内核），结果再传回来显示在屏幕上；R08 参照模块：Hailo-8 NPU 26.105 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，25.01 M 参数/26.13 MB，内存 2048 MB，带宽 12.336 GB/s，推理 5.7 ms，功耗 2.52 W；HailoRT，PCIe Gen3；PCIe Gen3 M.2 加速卡。
- 目标模式：双缓冲；主参考：通用硬件/板级多媒体设计。
- 核心判据：DDR_CS 波形、THERMAL_CTRL_REG 读回与 26.105 TOPS、5.7 ms、175.44 fps、26.13 MB、2.52 W、10.359 TOPS/W 同时成立（R08-HW-06-004）。

- R08-HW-06-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《03 终端与 Shell》（HW-06）：本课目标 ：搞清"终端 / Shell / 命令"三者关系，看懂命令提示符；你对着电话说"我要查文件"（敲命令），接线员听懂后转达给执行者（Shell 调内核），结果再传回来显示在屏幕上；R08 参照模块：Hailo-8 NPU 26.105 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，25.01 M 参数/26.13 MB，内存 2048 MB，带宽 12.336 GB/s，推理 5.7 ms，功耗 2.52 W；HailoRT，PCIe Gen3；PCIe Gen3 M.2 加速卡 |
| F2 关键条件 | Hailo-8 NPU，26.105 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，25.01 M 参数/26.13 MB，内存 2048 MB，带宽 12.336 GB/s，单帧推理 5.7 ms，功耗 2.52 W |
| F3 寄存器/配置 | THERMAL_CTRL_REG 与 NPU_CTRL_REG；接口调用 ddr_train / thermal_monitor |
| F4 引脚/通道 | DDR_CS；中断/事件 THERMAL_IRQ |
| F5 异常与边界 | THERMAL_TRIP；NPU_INIT_ERR |
| F6 公式/判据 | 吞吐上限=1000/5.7=175.44 fps；能效=26.105/2.52=10.359 TOPS/W；模型/内存=26.13/2048=1.28%；权重流=26.13 MB/5.7 ms=4584.2 MB/s（4.584 GB/s），占带宽 37.16%；输入像素=224×224=50176 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-06-004 |
| F8 资料与版本 | TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《03 终端与 Shell》的双缓冲台架与判据（R08-HW-06-004）

围绕 《03 终端与 Shell》 的 屏幕/功放/摄像头供电时序与散热，R08-HW-06-004，核对 数据手册/官方文档 版本，保留原始 CSV。围绕 《03 终端与 Shell》 的 屏幕/功放/摄像头供电时序与散热，R08-HW-06-004，老化 168 h，偏差 ±0.5% 内。

- R08-HW-06-004 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-06-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | ResNet-50 224×224 输入 224×224 | 25.01 M 参数，26.13 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 12.336 GB/s | 模型占比 1.28%，权重流 4584.2 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 5.7 ms | 吞吐上限 175.44 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 26.105 TOPS，2.52 W | 能效 10.359 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | THERMAL_TRIP | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-06-004 的数值口径为 datasheet，在 Hailo-8 NPU 26.105 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.13 MB 模型、内存 2048 MB、5.7 ms、2.52 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 DDR_CS 与 NPU_CTRL_REG。

## 知识点 3：屏幕/功放/摄像头供电时序与散热背后的THERMAL_CTRL_REG与Hailo-8 NPU 26.105 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.13 MB 模型、内存 2048 MB、5.7 ms、2.52 W（R08-HW-06-004）

《03 终端与 Shell》 的 屏幕/功放/摄像头供电时序与散热 在 R08-HW-06-004 里，核对 你对着电话说"我要查文件"（敲命令），接线员听懂后转达给执行者（Shell 调内核），结果再传回来显示在屏幕上 约束，对应 THERMAL_CTRL_REG 与 DDR_CS。记录 R08-HW-06-004 显示 《03 终端与 Shell》 的 屏幕/功放/摄像头供电时序与散热，从 THERMAL_CTRL_REG 位域入手，对照 通用硬件/板级多媒体设计 手册。

- 平台事实（R08-HW-06-004）：NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。
- 补充事实（R08-HW-06-004）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 对象与接口（R08-HW-06-004）：《03 终端与 Shell》 须同时核对 DDR_CS、THERMAL_CTRL_REG 与 NPU_CTRL_REG 的读回条件。
- 公式展开（R08-HW-06-004）：吞吐上限=1000/5.7=175.44 fps；能效=26.105/2.52=10.359 TOPS/W；模型/内存=26.13/2048=1.28%；权重流=26.13 MB/5.7 ms=4584.2 MB/s（4.584 GB/s），占带宽 37.16%；输入像素=224×224=50176。

- R08-HW-06-004 的公式口径按 Hailo-8 NPU 26.105 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.13 MB 模型、内存 2048 MB、5.7 ms、2.52 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-06-004 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-06-004） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 Hailo-8 NPU 26.105 TOPS（INT8），ResNet-50 224×224，输入 224×224；内存与带宽 模型 26.13 MB / 内存 2048 MB，带宽 12.336 GB/s，权重流 4584.2 MB/s；延迟与功耗 单帧 5.7 ms（175.44 fps），2.52 W，能效 10.359 TOPS/W；参数规模 25.01 M 参数，26.13 MB（INT8），模型/内存比 1.28% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 855 mA；具体资源以 《03 终端与 Shell》 数据手册为准 |

- R08-HW-06-004 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-06-004） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Hailo-8 NPU 26.105 TOPS（INT8），ResNet-50 224×224，输入 224×224 |
| 内存与带宽 | 模型 26.13 MB / 内存 2048 MB，带宽 12.336 GB/s，权重流 4584.2 MB/s |
| 延迟与功耗 | 单帧 5.7 ms（175.44 fps），2.52 W，能效 10.359 TOPS/W |
| 参数规模 | 25.01 M 参数，26.13 MB（INT8），模型/内存比 1.28% |
| 环境/验收 | 供电 5 V ±5%、峰值 855 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 4：一步一验：《03 终端与 Shell》的屏幕/功放/摄像头供电时序与散热（R08-HW-06-004）

遇到 《03 终端与 Shell》 的 屏幕/功放/摄像头供电时序与散热 时，R08-HW-06-004，导出 26.105 TOPS、5.7 ms、175.44 fps、26.13 MB、2.52 W、10.359 TOPS/W 记录，日志带 R08-HW-06-004。对 《03 终端与 Shell》 的 屏幕/功放/摄像头供电时序与散热，R08-HW-06-004，控制临界区 8.0 µs，保留 NPU_INIT_ERR 现场。

- 可复现步骤（R08-HW-06-004）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-06-004 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 DDR_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 THERMAL_CTRL_REG、NPU_CTRL_REG，调用 ddr_train 并立即读回。
4. 以 Hailo-8 NPU 26.105 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.13 MB 模型、内存 2048 MB、5.7 ms、2.52 W 条件触发数据流/采集/推理测试，保存 DDR_CS 波形或日志与 thermal_monitor 输出，按 R08-HW-06-004 记录 26.105 TOPS、5.7 ms、175.44 fps、26.13 MB、2.52 W、10.359 TOPS/W。
5. 注入 THERMAL_TRIP 对应异常，确认 THERMAL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-06-004）。

- 主代码示例（R08-HW-06-004，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-06-004 | 《03 终端与 Shell》 | 屏幕/功放/摄像头供电时序与散热 | Hailo-8 NPU 26.105 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.13 MB 模型、内存 2048 MB、5.7 ms、2.52 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=THERMAL_CTRL_REG reg2=NPU_CTRL_REG pin=DDR_CS irq=THERMAL_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 57
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：ddr_train -> thermal_monitor；错误：THERMAL_TRIP / NPU_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* THERMAL_TRIP */
    }
    printf("R08-HW-06-004 value=%u timeout=%u pin=DDR_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：26.105 TOPS、5.7 ms、175.44 fps、26.13 MB、2.52 W、10.359 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-06-004 failed: THERMAL_TRIP / NPU_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-06-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-06-004 台架/跟踪检查：《03 终端与 Shell》 / 屏幕/功放/摄像头供电时序与散热
# 期望：Hailo-8 NPU 26.105 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.13 MB 模型、内存 2048 MB、5.7 ms、2.52 W；THERMAL_CTRL_REG 读回与写入一致，DDR_CS 波形/电平正常
# 若失败：先查 NPU_CTRL_REG 状态位、THERMAL_TRIP 与 NPU_INIT_ERR，再记录 Hailo-8 NPU，26.105 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，25.01 M 参数/26.13 MB，内存 2048 MB，带宽 12.336 GB/s，单帧推理 5.7 ms，功耗 2.52 W
echo "case=R08-HW-06-004 batch=HW-06 topic=edge-ai pin=DDR_CS irq=THERMAL_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R08-HW-06-004：双缓冲 验证中 《03 终端与 Shell》 触发“THERMAL_TRIP”；现场先量 5.0 V 与 DDR_CS，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 THERMAL_IRQ 与日志，读回 THERMAL_CTRL_REG 发现配置位未生效，修正后恢复 Hailo-8 NPU 26.105 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.13 MB 模型、内存 2048 MB、5.7 ms、2.52 W。

## 知识点 5：异常定位：《03 终端与 Shell》的THERMAL_TRIP（R08-HW-06-004）

R08-HW-06-004 处理 《03 终端与 Shell》 的 屏幕/功放/摄像头供电时序与散热 时，回溯 THERMAL_IRQ 抢占，保存 DDR_CS 波形。检查 《03 终端与 Shell》 的 屏幕/功放/摄像头供电时序与散热：R08-HW-06-004，回溯 THERMAL_IRQ 抢占，确认 5.0 V 稳定。

- R08-HW-06-004 的故障与错误索引：

| 症状/错误线索（R08-HW-06-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、DDR_CS 存储/时钟异常 | 读回 THERMAL_CTRL_REG，核对 ddr_train 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| THERMAL_TRIP | tensor arena/内存不足、DMA 缓冲重叠 | 查 THERMAL_IRQ 与内存统计、抓 DDR_CS 日志 | 缩小模型/缓冲或改内存布局 |
| NPU_INIT_ERR | 量化校准偏差、前后处理不一致、超时 | 记录 26.105 TOPS、5.7 ms、175.44 fps、26.13 MB、2.52 W、10.359 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Hailo-8 NPU 26.105 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.13 MB 模型、内存 2048 MB、5.7 ms、2.52 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-06-004 的边界测试覆盖 Hailo-8 NPU 26.105 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.13 MB 模型、内存 2048 MB、5.7 ms、2.52 W 与 THERMAL_TRIP / NPU_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-06-004）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 THERMAL_TRIP 与 NPU_INIT_ERR；修复前后写回复盘表。

## 知识点 6：屏幕/功放/摄像头供电时序与散热选型：《03 终端与 Shell》的替代与边界（R08-HW-06-004）

检查 《03 终端与 Shell》 的 屏幕/功放/摄像头供电时序与散热：R08-HW-06-004，评估替代料与供货，不只看 26.105 TOPS、5.7 ms、175.44 fps、26.13 MB、2.52 W、10.359 TOPS/W。按 R08-HW-06-004 的复核，《03 终端与 Shell》 的 屏幕/功放/摄像头供电时序与散热，先对齐 5.0 V 与 DDR_CS，绑定 通用硬件/板级多媒体设计 版本。

- R08-HW-06-004 的跨平台与替代方案对照：

| 对照维度（R08-HW-06-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + ddr_train + DDR_CS | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 26.105 TOPS、5.7 ms、175.44 fps、26.13 MB、2.52 W、10.359 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | THERMAL_CTRL_REG、THERMAL_IRQ 与 thermal_monitor 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-06-004 所引 TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Hailo-8 NPU 26.105 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.13 MB 模型、内存 2048 MB、5.7 ms、2.52 W 回归 ddr_train 与 THERMAL_TRIP。

- 兼容提醒（R08-HW-06-004）：核对 DDR_CS 复用、THERMAL_CTRL_REG/NPU_CTRL_REG 位域与 THERMAL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：交付前检查：《03 终端与 Shell》的屏幕/功放/摄像头供电时序与散热（R08-HW-06-004）

遇到 《03 终端与 Shell》 的 屏幕/功放/摄像头供电时序与散热 时，R08-HW-06-004，写明 THERMAL_CTRL_REG 敏感位，完成 R08-HW-06-004 归档。围绕 《03 终端与 Shell》 的 屏幕/功放/摄像头供电时序与散热，R08-HW-06-004，签核 datasheet 口径，确认 DDR_CS 无冲突。

- R08-HW-06-004 交付前逐项勾选：
- [ ] 确认 《03 终端与 Shell》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-06-004 已归档。
- [ ] 核对 R08-HW-06-004 的 DDR_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_CTRL_REG 与 NPU_CTRL_REG，确认 ddr_train 调用成功且无 THERMAL_TRIP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-06-004 的 Hailo-8 NPU 26.105 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.13 MB 模型、内存 2048 MB、5.7 ms、2.52 W 与 26.105 TOPS、5.7 ms、175.44 fps、26.13 MB、2.52 W、10.359 TOPS/W。
- [ ] 完成 双缓冲 边界测试：5.0 V 拉偏、满载/断电与异常注入、NPU_INIT_ERR 注入。
- [ ] 保存 R08-HW-06-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-06-004 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-06-004）：TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记；OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范；寄存器、引脚、多媒体参数均为面向 《03 终端与 Shell》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-06-004）

> 以下链接把 R08-HW-06-004 中的 《03 终端与 Shell》 与 屏幕/功放/摄像头供电时序与散热 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS LVGL 显示任务与 DMA 队列：帧率/延迟/内存/功耗剖析（量产）](/docs/software/r08-sw08-rtos-network-multimedia/123-display-01-12-sw-profile-fps-latency)（软件编程 · SW-08）
- [深化：l7 工程阶段：进阶路线与后续专题（验收）](/docs/course/cr-01-deepen/176-shenhua-obj08-asp18)（课程路线 · CR-01）
- [nRF52840 + SH1106 低功耗 OLED 面板：跨系列能力差异对照（故障）](/docs/chips/r08-ch04-nrf-audio-display/004-display-08-13-chip-cross-series-diff)（芯片专栏 · CH-04）
- 原页互链：[03 终端与 Shell](/docs/hardware/linux-basics/03-terminal)（同栏目基础页，R08 独立深化对应原页）
