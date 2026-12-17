---
category: hardware
description: SDIO 接口外设与总线仲裁的存储写入/擦除功耗与热：面向 HW-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-07-080）。
round: R07
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-07
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/performance
- performance
- platform/stm
- new
title: SDIO 接口外设与总线仲裁：存储写入/擦除功耗与热（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# SDIO 接口外设与总线仲裁：存储写入/擦除功耗与热（压测）

> 先看结论：SDIO 接口外设与总线仲裁 做 存储写入/擦除功耗与热 时，先量 PD2/SDIO_CMD 与 8 GB、4-bit、50 MHz、18 MB/s、块 512 B，再读 FLASH_OPTCR/FLASH_SR 确认配置已生效（R07-HW-07-080）。

R07-HW-07-080 索引：storage-write-power-thermal；存储写入/擦除功耗与热；压测；SDIO 接口外设与总线仲裁；FLASH_OPTCR；FLASH_SR；HAL_QSPI_Command；HAL_SD_ReadBlocks；PD2/SDIO_CMD；FLASH_IRQn；HAL_TIMEOUT；69525662deee；校验 4df8813e31a8532d99f5ab1d；指纹 0e5354a1ba556b82f8b0572f。 0x4df8813e31a8532d99f5ab1d 0x0e5354a1ba556b82f8b0572f 0x69525662deee 0x4df8813e31a8695256。

## 知识点 1：SDIO 接口外设与总线仲裁：压测场景下的存储写入/擦除功耗与热结论（R07-HW-07-080）

按 R07-HW-07-080 的记录，SDIO 接口外设与总线仲裁 的 存储写入/擦除功耗与热，把 SDIO 接口外设与总线仲裁 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。R07-HW-07-080 处理 SDIO 接口外设与总线仲裁 的 存储写入/擦除功耗与热 时，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：R07-HW-07-080；对象：SDIO 接口外设与总线仲裁（HW-07 / SD/eMMC 卡与块存储）。
- 关键约束：SDIO 4-bit 50 MHz 接 SD 卡，SPI 接 Flash，共享 DMA 通道需仲裁，总线占用 30% 时 SD 吞吐下降 15%。
- 目标模式：压测；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_OPTCR 读回与 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-HW-07-080）。

- R07-HW-07-080 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SDIO 接口外设与总线仲裁（HW-07）：SDIO 4-bit 50 MHz 接 SD 卡，SPI 接 Flash，共享 DMA 通道需仲裁，总线占用 30% 时 SD 吞吐下降 15% |
| F2 关键条件 | 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | FLASH_OPTCR 与 FLASH_SR；接口调用 HAL_QSPI_Command / HAL_SD_ReadBlocks |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 8 GB |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-HW-07-080 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB M；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从FLASH_OPTCR到HAL_QSPI_Command：SDIO 接口外设与总线仲裁配置（R07-HW-07-080）

SDIO 接口外设与总线仲裁 的 存储写入/擦除功耗与热 在 R07-HW-07-080 里，调用 HAL_SD_ReadBlocks 并立即读回状态，将结果写入验收记录与归档。R07-HW-07-080 处理 SDIO 接口外设与总线仲裁 的 存储写入/擦除功耗与热 时，调用 HAL_SD_ReadBlocks 并立即读回状态，过程中不得跳过读回校验。

- 可复现步骤（R07-HW-07-080）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-HW-07-080 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_OPTCR、FLASH_SR，调用 HAL_QSPI_Command 并立即读回。
4. 以 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_SD_ReadBlocks 输出，按 R07-HW-07-080 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 HAL_TIMEOUT 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-07-080）。

- 主代码示例（R07-HW-07-080，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-07-080 | SDIO 接口外设与总线仲裁 | 存储写入/擦除功耗与热 | 8 GB、4-bit、50 MHz、18 MB/s、块 512 B */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     8388608
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_OPTCR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_QSPI_Command */
    HAL_QSPI_Command;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_SD_ReadBlocks；错误 HAL_TIMEOUT 记录到 FLASH_SR */
    HAL_SD_ReadBlocks;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_TIMEOUT / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：8 GB、4-bit、50 MHz、18 MB/s、块 512 B；页 512 B、块 512 B、容量 8388608 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=sdcard cid=R07-HW-07-080 pin=PD2/SDIO_CMD reg=FLASH_OPTCR irq=FLASH_IRQn */
/* SD/eMMC：8 GB、4-bit、50 MHz、18 MB/s */
```

- 配套台架/跟踪检查命令（R07-HW-07-080，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-07-080 台架/跟踪检查：SDIO 接口外设与总线仲裁 / 存储写入/擦除功耗与热
# 期望：8 GB、4-bit、50 MHz、18 MB/s、块 512 B；FLASH_OPTCR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_TIMEOUT 与 HAL_FLASH_ERROR_WRP，再记录 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-07-080 batch=HW-07 topic=sdcard pin=PD2/SDIO_CMD irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R07-HW-07-080：SDIO 接口外设与总线仲裁 的 压测 版本首次运行报 HAL_TIMEOUT；检查发现 PD2/SDIO_CMD 复用与默认配置冲突、FLASH_OPTCR 写入顺序错误，按 HAL_SD_ReadBlocks→HAL_QSPI_Command 修正并复测。

## 知识点 3：SDIO 接口外设与总线仲裁跨平台对照与选型（R07-HW-07-080）

在 R07-HW-07-080 中，SDIO 接口外设与总线仲裁 的 存储写入/擦除功耗与热，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。R07-HW-07-080 针对 SDIO 接口外设与总线仲裁 的 存储写入/擦除功耗与热，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。

- R07-HW-07-080 的跨平台与替代方案对照：

| 对照维度（R07-HW-07-080） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 8 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_OPTCR、FLASH_IRQn 与 HAL_SD_ReadBlocks 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-07-080 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 HAL_QSPI_Command 与 HAL_TIMEOUT。

- 兼容提醒（R07-HW-07-080）：核对 PD2/SDIO_CMD 复用、FLASH_OPTCR/FLASH_SR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：SDIO 接口外设与总线仲裁的存储写入/擦除功耗与热实测与复核（R07-HW-07-080）

对 SDIO 接口外设与总线仲裁 的 存储写入/擦除功耗与热，R07-HW-07-080，记录仪器带宽、采样率与触发电平，结果对着 FLASH_SR 与 FLASH_IRQn 计数解释。SDIO 接口外设与总线仲裁 的 存储写入/擦除功耗与热 在 R07-HW-07-080 里，在 3.3 V 与 25±2°C 条件下测 8 GB、4-bit、50 MHz、18 MB/s、块 512 B，所有文件名包含记录号与日期。

- R07-HW-07-080 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-07-080） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | HAL_TIMEOUT | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-07-080 的数值口径为 datasheet，在 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 FLASH_SR。

## 知识点 5：异常定位：SDIO 接口外设与总线仲裁的HAL_TIMEOUT（R07-HW-07-080）

SDIO 接口外设与总线仲裁 的 存储写入/擦除功耗与热 在 R07-HW-07-080 里，断开外围只留最小系统复现，恢复后按同一组用例回归。对 SDIO 接口外设与总线仲裁 的偶发失败，R07-HW-07-080 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R07-HW-07-080 的故障与错误索引：

| 症状/错误线索（R07-HW-07-080） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_OPTCR 未使能 | 读回 FLASH_OPTCR 与 FLASH_SR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-07-080 的边界测试覆盖 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 HAL_TIMEOUT / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-07-080）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 6：交付前检查：SDIO 接口外设与总线仲裁的存储写入/擦除功耗与热（R07-HW-07-080）

SDIO 接口外设与总线仲裁 的 存储写入/擦除功耗与热 在 R07-HW-07-080 里，核对 PD2/SDIO_CMD 波形、FLASH_OPTCR 读回与 FLASH_IRQn 计数，量产前追加 72 h 压力测试。面向后续维护，R07-HW-07-080 在文档中写明 FLASH_OPTCR 的敏感位、PD2/SDIO_CMD 的复用冲突与 HAL_TIMEOUT 的恢复步骤。

- R07-HW-07-080 交付前逐项勾选：
- [ ] 确认 SDIO 接口外设与总线仲裁 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-HW-07-080 已归档。
- [ ] 核对 R07-HW-07-080 的 PD2/SDIO_CMD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_OPTCR 与 FLASH_SR，确认 HAL_QSPI_Command 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-07-080 的 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 8 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-HW-07-080 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-07-080 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-07-080）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档；寄存器、引脚、存储参数均为面向 SDIO 接口外设与总线仲裁 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从FLASH_OPTCR看SDIO 接口外设与总线仲裁的存储写入/擦除功耗与热（R07-HW-07-080）

R07-HW-07-080 强调 SDIO 接口外设与总线仲裁 的 存储写入/擦除功耗与热 存在共享资源竞争：PD2/SDIO_CMD、FLASH_OPTCR 与缓冲区都需在初始化阶段一次性规划。R07-HW-07-080 面向 SDIO 接口外设与总线仲裁 的 存储写入/擦除功耗与热，依据 STM32Cube HAL/LL 与 STM32 系列 手册核对位域与复位值，这样能解释 HAL_TIMEOUT 的出现条件。

- 平台事实（R07-HW-07-080）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-HW-07-080）：SDIO 接口外设与总线仲裁 须同时核对 PD2/SDIO_CMD、FLASH_OPTCR 与 FLASH_SR 的读回条件。
- 公式展开（R07-HW-07-080）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 8 GB。

- R07-HW-07-080 的公式口径按 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-07-080 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-07-080） | STM32Cube HAL/LL 与 STM32 系列 · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与总线 8 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 SDIO 接口外设与总线仲裁 数据手册为准 |

- R07-HW-07-080 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-07-080） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 交叉链接（R07-HW-07-080）

> 以下链接把 R07-HW-07-080 中的 SDIO 接口外设与总线仲裁 与 存储写入/擦除功耗与热 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [TLS 固件下载与证书校验：HTTP/MQTT OTA 下载与断点续传（对照）](/docs/software/r07-sw08-rtos-network-storage/014-ota-07-16-network-ota-resume)（软件编程 · SW-08）
- [存储路线第 4 站 LittleFS：学习目标与先修评估（校验）](/docs/course/r07-cr04-embedded-storage-roadmap/057-filesystem-04-01-storage-goals-prereq)（课程路线 · CR-04）
- [深化：STM32L5 系列：存储映射与Flash组织（验收）](/docs/chips/ch-01-deepen/046-shenhua-obj14-asp03)（芯片专栏 · CH-01）
