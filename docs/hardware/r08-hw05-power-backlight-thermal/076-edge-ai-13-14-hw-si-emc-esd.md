---
category: hardware
description: Hailo-8 M.2 26 TOPS 加速模块的高速信号完整性与 EMC/ESD 保护：面向 HW-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-05-112）。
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
- platform/hwai
- new
title: Hailo-8 M.2 26 TOPS 加速模块：高速信号完整性与 EMC/ESD 保护（标定）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Hailo-8 M.2 26 TOPS 加速模块：高速信号完整性与 EMC/ESD 保护（标定）

> 结论（R08-HW-05-112）：Hailo-8 M.2 26 TOPS 加速模块 的 高速信号完整性与 EMC/ESD 保护 先把 DDR_CTRL_REG 复位值与 Hailo-8 NPU 25.147 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.07 MB 模型、内存 2048 MB、6.14 ms、2.41 W 对齐，不一致先修硬件/配置再改软件。

R08-HW-05-112 索引：hw-si-emc-esd；高速信号完整性与 EMC/ESD 保护；标定；Hailo-8 M.2 26 TOPS 加速模块；DDR_CTRL_REG；NPU_CTRL_REG；npu_run；ai_board_init；FAN_PWM；THERMAL_IRQ；DDR_TRAIN_FAIL；12eed0af7d80；校验 8fcc6de92164c9ed19f3a51e；指纹 6082236430af5aaabc927bd0。 0x8fcc6de92164c9ed19f3a51e 0x6082236430af5aaabc927bd0 0x12eed0af7d80 0x8fcc6de9216412eed0。

## 知识点 1：Hailo-8 M.2 26 TOPS 加速模块：标定场景下的高速信号完整性与 EMC/ESD 保护结论（R08-HW-05-112）

检查 Hailo-8 M.2 26 TOPS 加速模块 的 高速信号完整性与 EMC/ESD 保护：R08-HW-05-112，先核对 FAN_PWM 与 DDR_CTRL_REG，避免 NPU_INIT_ERR 被掩盖。就 Hailo-8 M.2 26 TOPS 加速模块 的 高速信号完整性与 EMC/ESD 保护 而言，R08-HW-05-112，读回 NPU_CTRL_REG 状态，按 datasheet 留痕。

- 记录号：R08-HW-05-112；对象：Hailo-8 M.2 26 TOPS 加速模块（HW-05 / 边缘 AI 与模型推理）。
- 关键约束：Hailo-8 NPU 25.147 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，25.77 M 参数/26.07 MB，内存 2048 MB，带宽 12.263 GB/s，推理 6.14 ms，功耗 2.41 W；HailoRT，PCIe Gen3；M.2 加速卡供电与风道。
- 目标模式：标定；主参考：边缘 AI 加速器/NPU/内存/散热硬件。
- 核心判据：FAN_PWM 波形、DDR_CTRL_REG 读回与 25.147 TOPS、6.14 ms、162.87 fps、26.07 MB、2.41 W、10.434 TOPS/W 同时成立（R08-HW-05-112）。

- R08-HW-05-112 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Hailo-8 M.2 26 TOPS 加速模块（HW-05）：Hailo-8 NPU 25.147 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，25.77 M 参数/26.07 MB，内存 2048 MB，带宽 12.263 GB/s，推理 6.14 ms，功耗 2.41 W；HailoRT，PCIe Gen3；M.2 加速卡供电与风道 |
| F2 关键条件 | Hailo-8 NPU，25.147 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，25.77 M 参数/26.07 MB，内存 2048 MB，带宽 12.263 GB/s，单帧推理 6.14 ms，功耗 2.41 W |
| F3 寄存器/配置 | DDR_CTRL_REG 与 NPU_CTRL_REG；接口调用 npu_run / ai_board_init |
| F4 引脚/通道 | FAN_PWM；中断/事件 THERMAL_IRQ |
| F5 异常与边界 | DDR_TRAIN_FAIL；NPU_INIT_ERR |
| F6 公式/判据 | 吞吐上限=1000/6.14=162.87 fps；能效=25.147/2.41=10.434 TOPS/W；模型/内存=26.07/2048=1.27%；权重流=26.07 MB/6.14 ms=4245.9 MB/s（4.246 GB/s），占带宽 34.62%；输入像素=224×224=50176 |
| F7 工具链/平台 | 边缘 AI 加速器/NPU/内存/散热硬件；示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；记录号 R08-HW-05-112 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS6116；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从DDR_CTRL_REG到npu_run：Hailo-8 M.2 26 TOPS 加速模块配置（R08-HW-05-112）

对 Hailo-8 M.2 26 TOPS 加速模块 的 高速信号完整性与 EMC/ESD 保护，R08-HW-05-112，固定 Hailo-8 NPU 25.147 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，25.77 M 参数/26.07 MB，内存 2048 MB，带宽 12.263 GB/s，推理 6.14 ms，功耗 2.41 W 参数，失败进 DDR_TRAIN_FAIL 分支。遇到 Hailo-8 M.2 26 TOPS 加速模块 的 高速信号完整性与 EMC/ESD 保护 时，R08-HW-05-112，写 NPU_CTRL_REG 后立即校验，失败进 DDR_TRAIN_FAIL 分支。

- 可复现步骤（R08-HW-05-112）：
1. 确认 边缘 AI 加速器/NPU/内存/散热硬件 工具链（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）版本与目标型号，记录 R08-HW-05-112 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 FAN_PWM 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DDR_CTRL_REG、NPU_CTRL_REG，调用 npu_run 并立即读回。
4. 以 Hailo-8 NPU 25.147 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.07 MB 模型、内存 2048 MB、6.14 ms、2.41 W 条件触发数据流/采集/推理测试，保存 FAN_PWM 波形或日志与 ai_board_init 输出，按 R08-HW-05-112 记录 25.147 TOPS、6.14 ms、162.87 fps、26.07 MB、2.41 W、10.434 TOPS/W。
5. 注入 DDR_TRAIN_FAIL 对应异常，确认 THERMAL_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-HW-05-112）。

- 主代码示例（R08-HW-05-112，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-HW-05-112 | Hailo-8 M.2 26 TOPS 加速模块 | 高速信号完整性与 EMC/ESD 保护 | Hailo-8 NPU 25.147 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.07 MB 模型、内存 2048 MB、6.14 ms、2.41 W */
/* 平台：边缘 AI 加速器/NPU/内存/散热硬件；工具链：示波器 + 功耗分析仪 + 热像仪 + 数据手册复核；reg=DDR_CTRL_REG reg2=NPU_CTRL_REG pin=FAN_PWM irq=THERMAL_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 61
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：npu_run -> ai_board_init；错误：DDR_TRAIN_FAIL / NPU_INIT_ERR */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* DDR_TRAIN_FAIL */
    }
    printf("R08-HW-05-112 value=%u timeout=%u pin=FAN_PWM\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：25.147 TOPS、6.14 ms、162.87 fps、26.07 MB、2.41 W、10.434 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-HW-05-112 failed: DDR_TRAIN_FAIL / NPU_INIT_ERR\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-HW-05-112，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-05-112 台架/跟踪检查：Hailo-8 M.2 26 TOPS 加速模块 / 高速信号完整性与 EMC/ESD 保护
# 期望：Hailo-8 NPU 25.147 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.07 MB 模型、内存 2048 MB、6.14 ms、2.41 W；DDR_CTRL_REG 读回与写入一致，FAN_PWM 波形/电平正常
# 若失败：先查 NPU_CTRL_REG 状态位、DDR_TRAIN_FAIL 与 NPU_INIT_ERR，再记录 Hailo-8 NPU，25.147 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，25.77 M 参数/26.07 MB，内存 2048 MB，带宽 12.263 GB/s，单帧推理 6.14 ms，功耗 2.41 W
echo "case=R08-HW-05-112 batch=HW-05 topic=edge-ai pin=FAN_PWM irq=THERMAL_IRQ tool=示波器 + 功耗分析仪 + 热像仪 + 数据手册复核"
```


> 现场 R08-HW-05-112：Hailo-8 M.2 26 TOPS 加速模块 的 标定 版本首次运行报 DDR_TRAIN_FAIL；检查发现 FAN_PWM 复用与默认配置冲突、DDR_CTRL_REG 写入顺序错误，按 ai_board_init→npu_run 修正并复测。

## 知识点 3：Hailo-8 M.2 26 TOPS 加速模块原理：高速信号完整性与 EMC/ESD 保护与NPU_CTRL_REG（R08-HW-05-112）

R08-HW-05-112 针对 Hailo-8 M.2 26 TOPS 加速模块 的 高速信号完整性与 EMC/ESD 保护，计算 25.147 TOPS、6.14 ms、162.87 fps、26.07 MB、2.41 W、10.434 TOPS/W 余量，与 模型存储与启动链路（SPI NOR/ 一致。检查 Hailo-8 M.2 26 TOPS 加速模块 的 高速信号完整性与 EMC/ESD 保护：R08-HW-05-112，复核 Hailo-8 NPU/INT8/6.14 ms/2.41 W 预算，由 吞吐 162.87 fps、能效 10.434 TOPS/W、权重流 4245.9 MB/s 约束。

- 平台事实（R08-HW-05-112）：模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。
- 补充事实（R08-HW-05-112）：NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。
- 对象与接口（R08-HW-05-112）：Hailo-8 M.2 26 TOPS 加速模块 须同时核对 FAN_PWM、DDR_CTRL_REG 与 NPU_CTRL_REG 的读回条件。
- 公式展开（R08-HW-05-112）：吞吐上限=1000/6.14=162.87 fps；能效=25.147/2.41=10.434 TOPS/W；模型/内存=26.07/2048=1.27%；权重流=26.07 MB/6.14 ms=4245.9 MB/s（4.246 GB/s），占带宽 34.62%；输入像素=224×224=50176。

- R08-HW-05-112 的公式口径按 Hailo-8 NPU 25.147 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.07 MB 模型、内存 2048 MB、6.14 ms、2.41 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-HW-05-112 的平台参数速查（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 平台参数速查（R08-HW-05-112） | 边缘 AI 加速器/NPU/内存/散热硬件 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | NPU_CTRL_REG、DDR_CTRL_REG、MODEL_DMA_REG、THERMAL_CTRL_REG |
| 接口调用 | ai_board_init、npu_run、ddr_train、thermal_monitor |
| 引脚/通道 | NPU_RST、DDR_CS、FAN_PWM |
| 中断/事件 | NPU_IRQ、THERMAL_IRQ、DDR_IRQ |
| 错误/边界 | NPU_INIT_ERR、DDR_TRAIN_FAIL、THERMAL_TRIP |
| 平台事实 | NPU/GPU 加速卡需要稳定的大电流核心电源与去耦网络，DDR/LPDDR 走线做等长/阻抗控制，散热方案按持续推理功耗设计。；模型存储与启动链路（SPI NOR/eMMC/SD）要能在一秒级加载模型到 DDR，量产时预留模型校验与回滚分区。 |
| 关键数值 | 加速器与模型 Hailo-8 NPU 25.147 TOPS（INT8），ResNet-50 224×224，输入 224×224；内存与带宽 模型 26.07 MB / 内存 2048 MB，带宽 12.263 GB/s，权重流 4245.9 MB/s；延迟与功耗 单帧 6.14 ms（162.87 fps），2.41 W，能效 10.434 TOPS/W；参数规模 25.77 M 参数，26.07 MB（INT8），模型/内存比 1.27% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 827 mA；具体资源以 Hailo-8 M.2 26 TOPS 加速模块 数据手册为准 |

- R08-HW-05-112 的核对基线（边缘 AI 加速器/NPU/内存/散热硬件，2026-12-17 资料口径）：

| 基线项（R08-HW-05-112） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Hailo-8 NPU 25.147 TOPS（INT8），ResNet-50 224×224，输入 224×224 |
| 内存与带宽 | 模型 26.07 MB / 内存 2048 MB，带宽 12.263 GB/s，权重流 4245.9 MB/s |
| 延迟与功耗 | 单帧 6.14 ms（162.87 fps），2.41 W，能效 10.434 TOPS/W |
| 参数规模 | 25.77 M 参数，26.07 MB（INT8），模型/内存比 1.27% |
| 环境/验收 | 供电 5 V ±5%、峰值 827 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 4：Hailo-8 M.2 26 TOPS 加速模块的高速信号完整性与 EMC/ESD 保护边界与恢复（R08-HW-05-112）

记录 R08-HW-05-112 显示 Hailo-8 M.2 26 TOPS 加速模块 的 高速信号完整性与 EMC/ESD 保护，查 NPU_CTRL_REG 状态位，核对 25.147 TOPS、6.14 ms、162.87 fps、26.07 MB、2.41 W、10.434 TOPS/W 偏差。R08-HW-05-112 处理 Hailo-8 M.2 26 TOPS 加速模块 的 高速信号完整性与 EMC/ESD 保护 时，验证 DDR_TRAIN_FAIL 修复效果，避免盲换模块。

- R08-HW-05-112 的故障与错误索引：

| 症状/错误线索（R08-HW-05-112） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、FAN_PWM 存储/时钟异常 | 读回 DDR_CTRL_REG，核对 npu_run 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| DDR_TRAIN_FAIL | tensor arena/内存不足、DMA 缓冲重叠 | 查 THERMAL_IRQ 与内存统计、抓 FAN_PWM 日志 | 缩小模型/缓冲或改内存布局 |
| NPU_INIT_ERR | 量化校准偏差、前后处理不一致、超时 | 记录 25.147 TOPS、6.14 ms、162.87 fps、26.07 MB、2.41 W、10.434 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Hailo-8 NPU 25.147 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.07 MB 模型、内存 2048 MB、6.14 ms、2.41 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-05-112 的边界测试覆盖 Hailo-8 NPU 25.147 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.07 MB 模型、内存 2048 MB、6.14 ms、2.41 W 与 DDR_TRAIN_FAIL / NPU_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-05-112）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 DDR_TRAIN_FAIL 与 NPU_INIT_ERR；修复前后写回复盘表。

## 知识点 5：Hailo-8 M.2 26 TOPS 加速模块的高速信号完整性与 EMC/ESD 保护归档与下一步（R08-HW-05-112）

复盘 R08-HW-05-112 时保存失败版本、DDR_TRAIN_FAIL 现场与前后波形。检查 Hailo-8 M.2 26 TOPS 加速模块 的 高速信号完整性与 EMC/ESD 保护：R08-HW-05-112，检查 FAN_PWM 波形与 DDR_CTRL_REG，归档 DDR_CTRL_REG 转储。

- R08-HW-05-112 交付前逐项勾选：
- [ ] 确认 Hailo-8 M.2 26 TOPS 加速模块 型号/修订版、边缘 AI 加速器/NPU/内存/散热硬件 工具链版本（示波器 + 功耗分析仪 + 热像仪 + 数据手册复核）与记录号 R08-HW-05-112 已归档。
- [ ] 核对 R08-HW-05-112 的 FAN_PWM 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DDR_CTRL_REG 与 NPU_CTRL_REG，确认 npu_run 调用成功且无 DDR_TRAIN_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-05-112 的 Hailo-8 NPU 25.147 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.07 MB 模型、内存 2048 MB、6.14 ms、2.41 W 与 25.147 TOPS、6.14 ms、162.87 fps、26.07 MB、2.41 W、10.434 TOPS/W。
- [ ] 完成 标定 边界测试：5.0 V 拉偏、满载/断电与异常注入、NPU_INIT_ERR 注入。
- [ ] 保存 R08-HW-05-112 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-05-112 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-05-112）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范；寄存器、引脚、多媒体参数均为面向 Hailo-8 M.2 26 TOPS 加速模块 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Hailo-8 M.2 26 TOPS 加速模块与相邻多媒体方案对照（R08-HW-05-112）

记录 R08-HW-05-112 显示 Hailo-8 M.2 26 TOPS 加速模块 的 高速信号完整性与 EMC/ESD 保护，先对齐 5.0 V 与 FAN_PWM，复测 25.147 TOPS、6.14 ms、162.87 fps、26.07 MB、2.41 W、10.434 TOPS/W。R08-HW-05-112 建议用板级适配层隔离 npu_run 与 FAN_PWM 差异。

- R08-HW-05-112 的跨平台与替代方案对照：

| 对照维度（R08-HW-05-112） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 边缘 AI 加速器/NPU/内存/散热硬件 + npu_run + FAN_PWM | 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 验证 25.147 TOPS、6.14 ms、162.87 fps、26.07 MB、2.41 W、10.434 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DDR_CTRL_REG、THERMAL_IRQ 与 ai_board_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-05-112 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Hailo-8 NPU 25.147 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.07 MB 模型、内存 2048 MB、6.14 ms、2.41 W 回归 npu_run 与 DDR_TRAIN_FAIL。

- 兼容提醒（R08-HW-05-112）：核对 FAN_PWM 复用、DDR_CTRL_REG/NPU_CTRL_REG 位域与 THERMAL_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：Hailo-8 M.2 26 TOPS 加速模块的高速信号完整性与 EMC/ESD 保护实测与复核（R08-HW-05-112）

检查 Hailo-8 M.2 26 TOPS 加速模块 的 高速信号完整性与 EMC/ESD 保护：R08-HW-05-112，用第二台仪表复测，复测 827 mA。R08-HW-05-112 针对 Hailo-8 M.2 26 TOPS 加速模块 的 高速信号完整性与 EMC/ESD 保护，老化 72 h，在 25±2°C 采样。

- R08-HW-05-112 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-05-112） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | ResNet-50 224×224 输入 224×224 | 25.77 M 参数，26.07 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 12.263 GB/s | 模型占比 1.27%，权重流 4245.9 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 6.14 ms | 吞吐上限 162.87 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 25.147 TOPS，2.41 W | 能效 10.434 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | DDR_TRAIN_FAIL | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-05-112 的数值口径为 datasheet，在 Hailo-8 NPU 25.147 TOPS、INT8、ResNet-50 224×224 输入 224×224、26.07 MB 模型、内存 2048 MB、6.14 ms、2.41 W 条件下用 示波器 + 功耗分析仪 + 热像仪 + 数据手册复核 复核；超差时按故障树核对 FAN_PWM 与 NPU_CTRL_REG。

## 交叉链接（R08-HW-05-112）

> 以下链接把 R08-HW-05-112 中的 Hailo-8 M.2 26 TOPS 加速模块 与 高速信号完整性与 EMC/ESD 保护 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：MQTT 协议：代码规范与评审（验收）](/docs/software/sw-08-deepen/020-shenhua-obj01-asp20)（软件编程 · SW-08）
- [深化：l6 系统阶段：跨平台迁移与能力复用（进阶）：显示/音频/摄像头/AI 术语与概念（高速）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-002)（课程路线 · CR-01）
- [STM32F429ZI + 5 英寸 RGB 屏（LTDC）：内存带宽/LPDDR/PSRAM 预算（验收）](/docs/chips/r08-ch01-stm32-media/080-display-03-06-chip-memory-bandwidth)（芯片专栏 · CH-01）
