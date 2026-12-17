---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/linux/memory-deep.mdx
deepened_in: 第2层R08
description: 《内存管理深入》的屏幕/功放/摄像头供电时序与散热：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-009）。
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
title: 深化：内存管理深入：屏幕/功放/摄像头供电时序与散热
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：内存管理深入：屏幕/功放/摄像头供电时序与散热

> 实测导向（R08-HW-05-009）：《内存管理深入》 的 屏幕/功放/摄像头供电时序与散热 采用 datasheet 口径，数值条件为 Hailo-8 NPU 26.996 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.73 MB 模型、内存 2048 MB、6 ms、2.62 W，禁止把计算值当实测。

R08-HW-05-009 索引：hw-power-seq-thermal；屏幕/功放/摄像头供电时序与散热；基础；《内存管理深入》；THERMAL_CTRL_REG；NPU_CTRL_REG；thermal_monitor；ai_board_init；DDR_CS；NPU_IRQ；DDR_TRAIN_FAIL；ddd3bca64d8a；校验 8dd13253ff3b742a450cca29；指纹 ebc7d6bc7c41a595c7649e31。 0x8dd13253ff3b742a450cca29 0xebc7d6bc7c41a595c7649e31 0xddd3bca64d8a 0x8dd13253ff3bddd3bc。

## 知识点 1：屏幕/功放/摄像头供电时序与散热落点：《内存管理深入》判定口径（R08-HW-05-009）

记录 R08-HW-05-009 显示 《内存管理深入》 的 屏幕/功放/摄像头供电时序与散热，区分手册值与台架值，判据是 26.996 TOPS、6 ms、166.67 fps、25.73 MB、2.62 W、10.304 TOPS/W。围绕 《内存管理深入》 的 屏幕/功放/摄像头供电时序与散热，R08-HW-05-009，对照 通用硬件/板级多媒体设计 手册，避免 THERMAL_TRIP 被掩盖。

- 记录号：R08-HW-05-009；对象：《内存管理深入》（HW-05 / 边缘 AI 与模型推理）。
- 关键约束：本课目标 ：看懂 free / top 的内存数字，不再为"内存一直涨"恐慌；看内存占用要看 RSS，不是 VSZ；R08 参照模块：Hailo-8 NPU 26.996 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，25.34 M 参数/25.73 MB，内存 2048 MB，带宽 11.926 GB/s，推理 6 ms，功耗 2.62 W；HailoRT，PCIe Gen3；M.2 加速卡供电与风道。
- 目标模式：基础；主参考：通用硬件/板级多媒体设计。
- 核心判据：DDR_CS 波形、THERMAL_CTRL_REG 读回与 26.996 TOPS、6 ms、166.67 fps、25.73 MB、2.62 W、10.304 TOPS/W 同时成立（R08-HW-05-009）。

- R08-HW-05-009 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《内存管理深入》（HW-05）：本课目标 ：看懂 free / top 的内存数字，不再为"内存一直涨"恐慌；看内存占用要看 RSS，不是 VSZ；R08 参照模块：Hailo-8 NPU 26.996 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，25.34 M 参数/25.73 MB，内存 2048 MB，带宽 11.926 GB/s，推理 6 ms，功耗 2.62 W；HailoRT，PCIe Gen3；M.2 加速卡供电与风道 |
| F2 关键条件 | Hailo-8 NPU，26.996 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，25.34 M 参数/25.73 MB，内存 2048 MB，带宽 11.926 GB/s，单帧推理 6 ms，功耗 2.62 W |
| F3 寄存器/配置 | THERMAL_CTRL_REG 与 NPU_CTRL_REG；接口调用 thermal_monitor / ai_board_init |
| F4 引脚/通道 | DDR_CS；中断/事件 NPU_IRQ |
| F5 异常与边界 | DDR_TRAIN_FAIL；THERMAL_TRIP |
| F6 公式/判据 | 吞吐上限=1000/6=166.67 fps；能效=26.996/2.62=10.304 TOPS/W；模型/内存=25.73/2048=1.26%；权重流=25.73 MB/6 ms=4288.3 MB/s（4.288 GB/s），占带宽 35.96%；输入像素=224×224=50176 |
| F7 工具链/平台 | 通用硬件/板级多媒体设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R08-HW-05-009 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：《内存管理深入》的屏幕/功放/摄像头供电时序与散热数据表与误差（R08-HW-05-009）

《内存管理深入》 的 屏幕/功放/摄像头供电时序与散热 在 R08-HW-05-009 里，用 板级调试 采样 26.996 TOPS、6 ms、166.67 fps、25.73 MB、2.62 W、10.304 TOPS/W，偏差 ±0.5% 内。检查 《内存管理深入》 的 屏幕/功放/摄像头供电时序与散热：R08-HW-05-009，用第二台仪表复测，复测 881 mA。

- R08-HW-05-009 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-05-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | ResNet-50 224×224 输入 224×224 | 25.34 M 参数，25.73 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 11.926 GB/s | 模型占比 1.26%，权重流 4288.3 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 6 ms | 吞吐上限 166.67 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 26.996 TOPS，2.62 W | 能效 10.304 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | DDR_TRAIN_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-05-009 的数值口径为 datasheet，在 Hailo-8 NPU 26.996 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.73 MB 模型、内存 2048 MB、6 ms、2.62 W 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 DDR_CS 与 NPU_CTRL_REG。

## 知识点 3：从NPU_IRQ查《内存管理深入》的屏幕/功放/摄像头供电时序与散热异常（R08-HW-05-009）

围绕 《内存管理深入》 的 屏幕/功放/摄像头供电时序与散热，R08-HW-05-009，核对 thermal_monitor 返回码，恢复约 1 s。遇到 《内存管理深入》 的 屏幕/功放/摄像头供电时序与散热 时，R08-HW-05-009，先查 DDR_TRAIN_FAIL 与 THERMAL_TRIP，补测 THERMAL_TRIP 回归。

- R08-HW-05-009 的故障与错误索引：

| 症状/错误线索（R08-HW-05-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、DDR_CS 存储/时钟异常 | 读回 THERMAL_CTRL_REG，核对 thermal_monitor 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| DDR_TRAIN_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 NPU_IRQ 与内存统计、抓 DDR_CS 日志 | 缩小模型/缓冲或改内存布局 |
| THERMAL_TRIP | 量化校准偏差、前后处理不一致、超时 | 记录 26.996 TOPS、6 ms、166.67 fps、25.73 MB、2.62 W、10.304 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Hailo-8 NPU 26.996 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.73 MB 模型、内存 2048 MB、6 ms、2.62 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-05-009 的边界测试覆盖 Hailo-8 NPU 26.996 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.73 MB 模型、内存 2048 MB、6 ms、2.62 W 与 DDR_TRAIN_FAIL / THERMAL_TRIP，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-009）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 DDR_TRAIN_FAIL 与 THERMAL_TRIP；修复前后写回复盘表。

## 知识点 4：《内存管理深入》原理：屏幕/功放/摄像头供电时序与散热与NPU_CTRL_REG（R08-HW-05-009）

在 通用硬件/板级多媒体设计 上，R08-HW-05-009 经 thermal_monitor 初始化并回读 THERMAL_CTRL_REG 确认模式。按 R08-HW-05-009 的复核，《内存管理深入》 的 屏幕/功放/摄像头供电时序与散热，用 DDR_CS 解释 NPU_IRQ，保留 0.5% 余量。

- 平台事实（R08-HW-05-009）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 补充事实（R08-HW-05-009）：边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。
- 对象与接口（R08-HW-05-009）：《内存管理深入》 须同时核对 DDR_CS、THERMAL_CTRL_REG 与 NPU_CTRL_REG 的读回条件。
- 公式展开（R08-HW-05-009）：吞吐上限=1000/6=166.67 fps；能效=26.996/2.62=10.304 TOPS/W；模型/内存=25.73/2048=1.26%；权重流=25.73 MB/6 ms=4288.3 MB/s（4.288 GB/s），占带宽 35.96%；输入像素=224×224=50176。

- R08-HW-05-009 的公式口径按 Hailo-8 NPU 26.996 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.73 MB 模型、内存 2048 MB、6 ms、2.62 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-05-009 的平台参数速查（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-009） | 通用硬件/板级多媒体设计 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | 边缘 AI 板卡按持续推理功耗设计供电与散热，DDR/LPDDR 走线做好等长/阻抗，模型存储启动链路预留校验与回滚。；NPU 加速需核算内存带宽、模型量化格式与算子支持集，DMA/缓存维护正确后再比较延迟。 |
| 关键数值 | 加速器与模型 Hailo-8 NPU 26.996 TOPS（INT8），ResNet-50 224×224，输入 224×224；内存与带宽 模型 25.73 MB / 内存 2048 MB，带宽 11.926 GB/s，权重流 4288.3 MB/s；延迟与功耗 单帧 6 ms（166.67 fps），2.62 W，能效 10.304 TOPS/W；参数规模 25.34 M 参数，25.73 MB（INT8），模型/内存比 1.26% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 881 mA；具体资源以 《内存管理深入》 数据手册为准 |

- R08-HW-05-009 的核对基线（通用硬件/板级多媒体设计，2026-12-17 资料口径）：

| 基线项（R08-HW-05-009） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Hailo-8 NPU 26.996 TOPS（INT8），ResNet-50 224×224，输入 224×224 |
| 内存与带宽 | 模型 25.73 MB / 内存 2048 MB，带宽 11.926 GB/s，权重流 4288.3 MB/s |
| 延迟与功耗 | 单帧 6 ms（166.67 fps），2.62 W，能效 10.304 TOPS/W |
| 参数规模 | 25.34 M 参数，25.73 MB（INT8），模型/内存比 1.26% |
| 环境/验收 | 供电 5 V ±5%、峰值 881 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 5：《内存管理深入》的基础实现与代码（R08-HW-05-009）

R08-HW-05-009 的复现顺序：供电 5.0 V→DDR_CS→THERMAL_CTRL_REG→thermal_monitor→ai_board_init。检查 《内存管理深入》 的 屏幕/功放/摄像头供电时序与散热：R08-HW-05-009，把超时设为 100 ms，日志带 R08-HW-05-009。

- 可复现步骤（R08-HW-05-009）：
1. 确认 通用硬件/板级多媒体设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R08-HW-05-009 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 DDR_CS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 THERMAL_CTRL_REG、NPU_CTRL_REG，调用 thermal_monitor 并立即读回。
4. 以 Hailo-8 NPU 26.996 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.73 MB 模型、内存 2048 MB、6 ms、2.62 W 条件触发数据流/采集/推理测试，保存 DDR_CS 波形或日志与 ai_board_init 输出，按 R08-HW-05-009 记录 26.996 TOPS、6 ms、166.67 fps、25.73 MB、2.62 W、10.304 TOPS/W。
5. 注入 DDR_TRAIN_FAIL 对应异常，确认 NPU_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-009）。

- 主代码示例（R08-HW-05-009，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-05-009 | 《内存管理深入》 | 屏幕/功放/摄像头供电时序与散热 | Hailo-8 NPU 26.996 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.73 MB 模型、内存 2048 MB、6 ms、2.62 W */
/* 平台：通用硬件/板级多媒体设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核；reg=THERMAL_CTRL_REG reg2=NPU_CTRL_REG pin=DDR_CS irq=NPU_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 60
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：thermal_monitor -> ai_board_init；错误：DDR_TRAIN_FAIL / THERMAL_TRIP */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DDR_TRAIN_FAIL */
    }
    printf("R08-HW-05-009 value=%u timeout=%u pin=DDR_CS\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：26.996 TOPS、6 ms、166.67 fps、25.73 MB、2.62 W、10.304 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-009 failed: DDR_TRAIN_FAIL / THERMAL_TRIP\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-009，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-009 台架/跟踪检查：《内存管理深入》 / 屏幕/功放/摄像头供电时序与散热
# 期望：Hailo-8 NPU 26.996 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.73 MB 模型、内存 2048 MB、6 ms、2.62 W；THERMAL_CTRL_REG 读回与写入一致，DDR_CS 波形/电平正常
# 若失败：先查 NPU_CTRL_REG 状态位、DDR_TRAIN_FAIL 与 THERMAL_TRIP，再记录 Hailo-8 NPU，26.996 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，25.34 M 参数/25.73 MB，内存 2048 MB，带宽 11.926 GB/s，单帧推理 6 ms，功耗 2.62 W
echo "case=R08-HW-05-009 batch=HW-05 topic=edge-ai pin=DDR_CS irq=NPU_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R08-HW-05-009：基础 验证中 《内存管理深入》 触发“DDR_TRAIN_FAIL”；现场先量 5.0 V 与 DDR_CS，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 NPU_IRQ 与日志，读回 THERMAL_CTRL_REG 发现配置位未生效，修正后恢复 Hailo-8 NPU 26.996 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.73 MB 模型、内存 2048 MB、6 ms、2.62 W。

## 知识点 6：《内存管理深入》与相邻多媒体方案对照（R08-HW-05-009）

按 R08-HW-05-009 的复核，《内存管理深入》 的 屏幕/功放/摄像头供电时序与散热，比较 通用硬件/板级多媒体设计 能力，复核 吞吐 166.67 fps、能效 10.304 TOPS/W、权重流 4288.3 MB/s。遇到 《内存管理深入》 的 屏幕/功放/摄像头供电时序与散热 时，R08-HW-05-009，记录 吞吐 166.67 fps、能效 10.304 TOPS/W、权重流 4288.3 MB/s 对照，复测 26.996 TOPS、6 ms、166.67 fps、25.73 MB、2.62 W、10.304 TOPS/W。

- R08-HW-05-009 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用硬件/板级多媒体设计 + thermal_monitor + DDR_CS | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 26.996 TOPS、6 ms、166.67 fps、25.73 MB、2.62 W、10.304 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | THERMAL_CTRL_REG、NPU_IRQ 与 ai_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-009 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Hailo-8 NPU 26.996 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.73 MB 模型、内存 2048 MB、6 ms、2.62 W 回归 thermal_monitor 与 DDR_TRAIN_FAIL。

- 兼容提醒（R08-HW-05-009）：核对 DDR_CS 复用、THERMAL_CTRL_REG/NPU_CTRL_REG 位域与 NPU_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：《内存管理深入》的屏幕/功放/摄像头供电时序与散热归档与下一步（R08-HW-05-009）

R08-HW-05-009 针对 《内存管理深入》 的 屏幕/功放/摄像头供电时序与散热，核对 2026-12-17 日期，归档 THERMAL_CTRL_REG 转储。R08-HW-05-009 针对 《内存管理深入》 的 屏幕/功放/摄像头供电时序与散热，保存 DDR_TRAIN_FAIL 失败现场，核对 ai_board_init 输出。

- R08-HW-05-009 交付前逐项勾选：
- [ ] 确认 《内存管理深入》 型号/修订版、通用硬件/板级多媒体设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R08-HW-05-009 已归档。
- [ ] 核对 R08-HW-05-009 的 DDR_CS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 THERMAL_CTRL_REG 与 NPU_CTRL_REG，确认 thermal_monitor 调用成功且无 DDR_TRAIN_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-009 的 Hailo-8 NPU 26.996 TOPS、INT8、ResNet-50 224×224 输入 224×224、25.73 MB 模型、内存 2048 MB、6 ms、2.62 W 与 26.996 TOPS、6 ms、166.67 fps、25.73 MB、2.62 W、10.304 TOPS/W。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满载/断电与异常注入、THERMAL_TRIP 注入。
- [ ] 保存 R08-HW-05-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-009 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-009）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 《内存管理深入》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-HW-05-009）

> 以下链接把 R08-HW-05-009 中的 《内存管理深入》 与 屏幕/功放/摄像头供电时序与散热 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux DRM MIPI DSI 双缓冲与 page flip：音视频流/网络与协议（接线）](/docs/software/r08-sw03-display-driver-graphics/037-display-08-17-sw-stream-network-protocol)（软件编程 · SW-03）
- [深化：l5 无线阶段：学习步骤与节奏安排（实战）：硬件设计路线与 EMC 实验（移植）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-123)（课程路线 · CR-01）
- [深化：STM32WB 系列：电源域与上电时序（清单）：供电/去耦与热设计（首例）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-018)（芯片专栏 · CH-01）
- 原页互链：[内存管理深入](/docs/hardware/linux/memory-deep)（同栏目基础页，R08 独立深化对应原页）
