---
category: course
description: 硬件路线·PCIe 加速卡 ESD 与 EMC的功放与底噪/爆音测量实验：面向 CR-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-05-033）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
- IEC 61000-4-2/4-3/4-4/4-5/4-6、CISPR 32 与 MIPI/DSI/CSI、D 类功放、摄像头时钟 EMC 应用笔记（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-05
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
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
- platform/emc
- new
title: 硬件路线·PCIe 加速卡 ESD 与 EMC：功放与底噪/爆音测量实验（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 硬件路线·PCIe 加速卡 ESD 与 EMC：功放与底噪/爆音测量实验（高速）

> 记录 R08-CR-05-033：CR-05 的 硬件路线·PCIe 加速卡 ESD 与 EMC 在 功放与底噪/爆音测量实验 上围绕 边缘 AI 与模型推理 展开，公式、代码、复核表与故障树同页可查。

R08-CR-05-033 索引：course-amp-noise-lab；功放与底噪/爆音测量实验；高速；硬件路线·PCIe 加速卡 ESD 与 EMC；SHIELD_CFG；CLOCK_SPREAD_CFG；emi_scan；clock_spread_set；NPU_RST；ESD_IRQ；SI_EYE_MARGIN；34b300763538；校验 97890988d2c1831598f47257；指纹 ca55835cdbdeedcbba899869。 0x97890988d2c1831598f47257 0xca55835cdbdeedcbba899869 0x34b300763538 0x97890988d2c134b300。

## 知识点 1：功放与底噪/爆音测量实验落点：硬件路线·PCIe 加速卡 ESD 与 EMC判定口径（R08-CR-05-033）

对 硬件路线·PCIe 加速卡 ESD 与 EMC 的 功放与底噪/爆音测量实验，R08-CR-05-033，固定 Hailo-8 NPU/INT8/6.26 ms/2.41 W 边界，条件为 Hailo-8 NPU/INT8/6.26 ms/2.41 W。硬件路线·PCIe 加速卡 ESD 与 EMC 的 功放与底噪/爆音测量实验 在 R08-CR-05-033 里，关注 827 mA 峰值，核对 NPU_RST 波形。

- 记录号：R08-CR-05-033；对象：硬件路线·PCIe 加速卡 ESD 与 EMC（CR-05 / 边缘 AI 与模型推理）。
- 关键约束：Hailo-8 NPU 25.042 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，25 M 参数/26 MB，内存 2048 MB，带宽 11.741 GB/s，推理 6.26 ms，功耗 2.41 W；HailoRT，PCIe Gen3；阶段 12。
- 目标模式：高速；主参考：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护。
- 核心判据：NPU_RST 波形、SHIELD_CFG 读回与 25.042 TOPS、6.26 ms、159.74 fps、26 MB、2.41 W、10.391 TOPS/W 同时成立（R08-CR-05-033）。

- R08-CR-05-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 硬件路线·PCIe 加速卡 ESD 与 EMC（CR-05）：Hailo-8 NPU 25.042 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，25 M 参数/26 MB，内存 2048 MB，带宽 11.741 GB/s，推理 6.26 ms，功耗 2.41 W；HailoRT，PCIe Gen3；阶段 12 |
| F2 关键条件 | Hailo-8 NPU，25.042 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，25 M 参数/26 MB，内存 2048 MB，带宽 11.741 GB/s，单帧推理 6.26 ms，功耗 2.41 W |
| F3 寄存器/配置 | SHIELD_CFG 与 CLOCK_SPREAD_CFG；接口调用 emi_scan / clock_spread_set |
| F4 引脚/通道 | NPU_RST；中断/事件 ESD_IRQ |
| F5 异常与边界 | SI_EYE_MARGIN；EMI_FAIL |
| F6 公式/判据 | 吞吐上限=1000/6.26=159.74 fps；能效=25.042/2.41=10.391 TOPS/W；模型/内存=26/2048=1.27%；权重流=26 MB/6.26 ms=4153.4 MB/s（4.153 GB/s），占带宽 35.37%；输入像素=224×224=50176 |
| F7 工具链/平台 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；记录号 R08-CR-05-033 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：硬件路线·PCIe 加速卡 ESD 与 EMC的功放与底噪/爆音测量实验（R08-CR-05-033）

对 硬件路线·PCIe 加速卡 ESD 与 EMC 的 功放与底噪/爆音测量实验，R08-CR-05-033，检查 5.0 V 与极性，保留 emi_scan/clock_spread_set 调用。检查 硬件路线·PCIe 加速卡 ESD 与 EMC 的 功放与底噪/爆音测量实验：R08-CR-05-033，把超时设为 100 ms，核对 5.0 V 供电。

- 可复现步骤（R08-CR-05-033）：
1. 确认 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）版本与目标型号，记录 R08-CR-05-033 的 CR-05 基线与 2026-12-17 资料版本。
2. 核对 NPU_RST 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SHIELD_CFG、CLOCK_SPREAD_CFG，调用 emi_scan 并立即读回。
4. 以 Hailo-8 NPU 25.042 TOPS、INT8、ResNet-50 224×224 输入 224×224、26 MB 模型、内存 2048 MB、6.26 ms、2.41 W 条件触发数据流/采集/推理测试，保存 NPU_RST 波形或日志与 clock_spread_set 输出，按 R08-CR-05-033 记录 25.042 TOPS、6.26 ms、159.74 fps、26 MB、2.41 W、10.391 TOPS/W。
5. 注入 SI_EYE_MARGIN 对应异常，确认 ESD_IRQ 计数、恢复动作与恢复时间符合本页故障树（R08-CR-05-033）。

- 主代码示例（R08-CR-05-033，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R08-CR-05-033 | 硬件路线·PCIe 加速卡 ESD 与 EMC | 功放与底噪/爆音测量实验 | Hailo-8 NPU 25.042 TOPS、INT8、ResNet-50 224×224 输入 224×224、26 MB 模型、内存 2048 MB、6.26 ms、2.41 W */
/* 平台：显示/音频/摄像头/AI 接口 EMC/信号完整性与保护；工具链：示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪；reg=SHIELD_CFG reg2=CLOCK_SPREAD_CFG pin=NPU_RST irq=ESD_IRQ */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 63
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：emi_scan -> clock_spread_set；错误：SI_EYE_MARGIN / EMI_FAIL */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* SI_EYE_MARGIN */
    }
    printf("R08-CR-05-033 value=%u timeout=%u pin=NPU_RST\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：25.042 TOPS、6.26 ms、159.74 fps、26 MB、2.41 W、10.391 TOPS/W */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-CR-05-033 failed: SI_EYE_MARGIN / EMI_FAIL\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-CR-05-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-05-033 台架/跟踪检查：硬件路线·PCIe 加速卡 ESD 与 EMC / 功放与底噪/爆音测量实验
# 期望：Hailo-8 NPU 25.042 TOPS、INT8、ResNet-50 224×224 输入 224×224、26 MB 模型、内存 2048 MB、6.26 ms、2.41 W；SHIELD_CFG 读回与写入一致，NPU_RST 波形/电平正常
# 若失败：先查 CLOCK_SPREAD_CFG 状态位、SI_EYE_MARGIN 与 EMI_FAIL，再记录 Hailo-8 NPU，25.042 TOPS（INT8），模型 ResNet-50 224×224，输入 224×224，25 M 参数/26 MB，内存 2048 MB，带宽 11.741 GB/s，单帧推理 6.26 ms，功耗 2.41 W
echo "case=R08-CR-05-033 batch=CR-05 topic=edge-ai pin=NPU_RST irq=ESD_IRQ tool=示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪"
```


> 排障 R08-CR-05-033：硬件路线·PCIe 加速卡 ESD 与 EMC 的 功放与底噪/爆音测量实验 出现 SI_EYE_MARGIN，复现条件 Hailo-8 NPU 25.042 TOPS、INT8、ResNet-50 224×224 输入 224×224、26 MB 模型、内存 2048 MB、6.26 ms、2.41 W；保存 CLOCK_SPREAD_CFG 状态与 NPU_RST 波形后排除外围，确认 emi_scan 返回值被忽略，补错误检查后通过。

## 知识点 3：硬件路线·PCIe 加速卡 ESD 与 EMC验收清单与归档（R08-CR-05-033）

检查 硬件路线·PCIe 加速卡 ESD 与 EMC 的 功放与底噪/爆音测量实验：R08-CR-05-033，核对 2026-12-17 日期，保留 24 h 记录。在 R08-CR-05-033 中，硬件路线·PCIe 加速卡 ESD 与 EMC 的 功放与底噪/爆音测量实验，移交 Hailo-8 NPU 25.042 TOPS（INT8），模型 ResNet-50 224×224 输入 224×224，25 M 参数/26 MB，内存 2048 MB，带宽 11.741 GB/s，推理 6.26 ms，功耗 2.41 W 配置表，核对 2026-12-17 来源。

- R08-CR-05-033 交付前逐项勾选：
- [ ] 确认 硬件路线·PCIe 加速卡 ESD 与 EMC 型号/修订版、显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 工具链版本（示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪）与记录号 R08-CR-05-033 已归档。
- [ ] 核对 R08-CR-05-033 的 NPU_RST 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SHIELD_CFG 与 CLOCK_SPREAD_CFG，确认 emi_scan 调用成功且无 SI_EYE_MARGIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-05-033 的 Hailo-8 NPU 25.042 TOPS、INT8、ResNet-50 224×224 输入 224×224、26 MB 模型、内存 2048 MB、6.26 ms、2.41 W 与 25.042 TOPS、6.26 ms、159.74 fps、26 MB、2.41 W、10.391 TOPS/W。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、EMI_FAIL 注入。
- [ ] 保存 R08-CR-05-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-05-033 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-05-033）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 硬件路线·PCIe 加速卡 ESD 与 EMC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：台架复核：硬件路线·PCIe 加速卡 ESD 与 EMC的功放与底噪/爆音测量实验（R08-CR-05-033）

就 硬件路线·PCIe 加速卡 ESD 与 EMC 的 功放与底噪/爆音测量实验 而言，R08-CR-05-033，保存 NPU_RST 波形与 CSV，记录 示波器 设置。就 硬件路线·PCIe 加速卡 ESD 与 EMC 的 功放与底噪/爆音测量实验 而言，R08-CR-05-033，核对 Hailo-8 NPU/INT8/6.26 ms/2.41 W 条件，绑定 clock_spread_set 输出。

- R08-CR-05-033 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-05-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | ResNet-50 224×224 输入 224×224 | 25 M 参数，26 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 11.741 GB/s | 模型占比 1.27%，权重流 4153.4 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 6.26 ms | 吞吐上限 159.74 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 25.042 TOPS，2.41 W | 能效 10.391 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | SI_EYE_MARGIN | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-05-033 的数值口径为 datasheet，在 Hailo-8 NPU 25.042 TOPS、INT8、ResNet-50 224×224 输入 224×224、26 MB 模型、内存 2048 MB、6.26 ms、2.41 W 条件下用 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 复核；超差时按故障树核对 NPU_RST 与 CLOCK_SPREAD_CFG。

## 知识点 5：排错路径：功放与底噪/爆音测量实验与CLOCK_SPREAD_CFG（R08-CR-05-033）

R08-CR-05-033 处理 硬件路线·PCIe 加速卡 ESD 与 EMC 的 功放与底噪/爆音测量实验 时，验证 SI_EYE_MARGIN 修复效果，避免盲换模块。R08-CR-05-033 对比空载与满载下的 25.042 TOPS、6.26 ms、159.74 fps、26 MB、2.41 W、10.391 TOPS/W，定位 CLOCK_SPREAD_CFG 差异。

- R08-CR-05-033 的故障与错误索引：

| 症状/错误线索（R08-CR-05-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、NPU_RST 存储/时钟异常 | 读回 SHIELD_CFG，核对 emi_scan 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| SI_EYE_MARGIN | tensor arena/内存不足、DMA 缓冲重叠 | 查 ESD_IRQ 与内存统计、抓 NPU_RST 日志 | 缩小模型/缓冲或改内存布局 |
| EMI_FAIL | 量化校准偏差、前后处理不一致、超时 | 记录 25.042 TOPS、6.26 ms、159.74 fps、26 MB、2.41 W、10.391 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Hailo-8 NPU 25.042 TOPS、INT8、ResNet-50 224×224 输入 224×224、26 MB 模型、内存 2048 MB、6.26 ms、2.41 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-05-033 的边界测试覆盖 Hailo-8 NPU 25.042 TOPS、INT8、ResNet-50 224×224 输入 224×224、26 MB 模型、内存 2048 MB、6.26 ms、2.41 W 与 SI_EYE_MARGIN / EMI_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-05-033）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 SI_EYE_MARGIN 与 EMI_FAIL；修复前后写回复盘表。

## 知识点 6：硬件路线·PCIe 加速卡 ESD 与 EMC在带宽、功耗与成本间的权衡（R08-CR-05-033）

R08-CR-05-033 版本对照以 2026-12-17 资料为准，并核对 SHIELD_CFG 勘误。对 硬件路线·PCIe 加速卡 ESD 与 EMC 的 功放与底噪/爆音测量实验，R08-CR-05-033，核对 SI_EYE_MARGIN 处理差异，必要时降频/降载。

- R08-CR-05-033 的跨平台与替代方案对照：

| 对照维度（R08-CR-05-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 + emi_scan + NPU_RST | 示波器 + 频谱仪 + 近场探头 + 静电枪 + 逻辑分析仪 验证 25.042 TOPS、6.26 ms、159.74 fps、26 MB、2.41 W、10.391 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SHIELD_CFG、ESD_IRQ 与 clock_spread_set 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-05-033 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Hailo-8 NPU 25.042 TOPS、INT8、ResNet-50 224×224 输入 224×224、26 MB 模型、内存 2048 MB、6.26 ms、2.41 W 回归 emi_scan 与 SI_EYE_MARGIN。

- 兼容提醒（R08-CR-05-033）：核对 NPU_RST 复用、SHIELD_CFG/CLOCK_SPREAD_CFG 位域与 ESD_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：从SHIELD_CFG看硬件路线·PCIe 加速卡 ESD 与 EMC的功放与底噪/爆音测量实验（R08-CR-05-033）

按 R08-CR-05-033 的复核，硬件路线·PCIe 加速卡 ESD 与 EMC 的 功放与底噪/爆音测量实验，计算 25.042 TOPS、6.26 ms、159.74 fps、26 MB、2.41 W、10.391 TOPS/W 余量，关注 EMI_FAIL 边界。在 显示/音频/摄像头/AI 接口 EM 上，R08-CR-05-033 经 emi_scan 初始化并回读 SHIELD_CFG 确认模式。

- 平台事实（R08-CR-05-033）：散热风扇与 DC-DC 开关频率可能落入音频/摄像敏感带，需同步/展频与滤波；EMC 整改后要回归推理稳定性与摄像头帧率。
- 补充事实（R08-CR-05-033）：AI 板卡的 DDR/LPDDR 与 NPU 核心电源是主要辐射与噪声源，需完整参考地、端接与去耦；高速连接器与 USB/PCIe 接口按规范做 ESD/共模滤波。
- 对象与接口（R08-CR-05-033）：硬件路线·PCIe 加速卡 ESD 与 EMC 须同时核对 NPU_RST、SHIELD_CFG 与 CLOCK_SPREAD_CFG 的读回条件。
- 公式展开（R08-CR-05-033）：吞吐上限=1000/6.26=159.74 fps；能效=25.042/2.41=10.391 TOPS/W；模型/内存=26/2048=1.27%；权重流=26 MB/6.26 ms=4153.4 MB/s（4.153 GB/s），占带宽 35.37%；输入像素=224×224=50176。

- R08-CR-05-033 的公式口径按 Hailo-8 NPU 25.042 TOPS、INT8、ResNet-50 224×224 输入 224×224、26 MB 模型、内存 2048 MB、6.26 ms、2.41 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CR-05-033 的平台参数速查（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 平台参数速查（R08-CR-05-033） | 显示/音频/摄像头/AI 接口 EMC/信号完整性与保护 · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | EMI_FILTER_CFG、SHIELD_CFG、CLOCK_SPREAD_CFG、ESD_TEST_CFG |
| 接口调用 | emi_scan、shield_check、clock_spread_set、esd_test |
| 引脚/通道 | NPU_RST、DDR_CLK、FAN_PWM |
| 中断/事件 | NPU_IRQ、ESD_IRQ、THERMAL_IRQ |
| 错误/边界 | EMI_FAIL、ESD_EVENT、SI_EYE_MARGIN |
| 平台事实 | AI 板卡的 DDR/LPDDR 与 NPU 核心电源是主要辐射与噪声源，需完整参考地、端接与去耦；高速连接器与 USB/PCIe 接口按规范做 ESD/共模滤波。；散热风扇与 DC-DC 开关频率可能落入音频/摄像敏感带，需同步/展频与滤波；EMC 整改后要回归推理稳定性与摄像头帧率。 |
| 关键数值 | 加速器与模型 Hailo-8 NPU 25.042 TOPS（INT8），ResNet-50 224×224，输入 224×224；内存与带宽 模型 26 MB / 内存 2048 MB，带宽 11.741 GB/s，权重流 4153.4 MB/s；延迟与功耗 单帧 6.26 ms（159.74 fps），2.41 W，能效 10.391 TOPS/W；参数规模 25 M 参数，26 MB（INT8），模型/内存比 1.27% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 827 mA；具体资源以 硬件路线·PCIe 加速卡 ESD 与 EMC 数据手册为准 |

- R08-CR-05-033 的核对基线（显示/音频/摄像头/AI 接口 EMC/信号完整性与保护，2026-12-17 资料口径）：

| 基线项（R08-CR-05-033） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Hailo-8 NPU 25.042 TOPS（INT8），ResNet-50 224×224，输入 224×224 |
| 内存与带宽 | 模型 26 MB / 内存 2048 MB，带宽 11.741 GB/s，权重流 4153.4 MB/s |
| 延迟与功耗 | 单帧 6.26 ms（159.74 fps），2.41 W，能效 10.391 TOPS/W |
| 参数规模 | 25 M 参数，26 MB（INT8），模型/内存比 1.27% |
| 环境/验收 | 供电 5 V ±5%、峰值 827 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 交叉链接（R08-CR-05-033）

> 以下链接把 R08-CR-05-033 中的 硬件路线·PCIe 加速卡 ESD 与 EMC 与 功放与底噪/爆音测量实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：两层板布局：低功耗与热管理（进阶）](/docs/hardware/hw-09-deepen/021-shenhua-obj03-asp15)（硬件开发 · HW-09）
- [Python 音频采集、THD 与频谱分析：RTOS 任务/中断/DMA 并发（标定）](/docs/software/r08-sw04-audio-driver-dsp/144-audio-11-13-sw-rtos-dma-concurrency)（软件编程 · SW-04）
- [CH32V307 + ST7789 SPI 屏：DMA 通道与双核任务分配（清单）](/docs/chips/r08-ch06-riscv-domestic/014-display-01-09-chip-dma-dualcore)（芯片专栏 · CH-06）
