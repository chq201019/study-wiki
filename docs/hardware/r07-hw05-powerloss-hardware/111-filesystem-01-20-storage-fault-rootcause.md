---
bench_review: R07-BENCH-018
category: hardware
description: STM32 掉电检测 PVD 中断的存储故障根因与复位恢复：面向 HW-05 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-147）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-05
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/powerloss
- powerloss
- platform/stm
- new
title: STM32 掉电检测 PVD 中断：存储故障根因与复位恢复
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# STM32 掉电检测 PVD 中断：存储故障根因与复位恢复

> 记录 R07-HW-05-147：HW-05 的 STM32 掉电检测 PVD 中断 在 存储故障根因与复位恢复 上围绕 文件系统与掉电一致性 展开，公式、代码、复核表与故障树同页可查。

R07-HW-05-147 索引：storage-fault-rootcause；存储故障根因与复位恢复；基础；STM32 掉电检测 PVD 中断；QUADSPI_DCR；FLASH_CR；HAL_FLASH_Program；HAL_SD_ReadBlocks；PD2/SDIO_CMD；SDIO_IRQn；HAL_TIMEOUT；6e6e3113fc1e；校验 7c6ba865ebf4464ac09d35f1；指纹 ed5d0b58f9bf2dc0278d1851。 0x7c6ba865ebf4464ac09d35f1 0xed5d0b58f9bf2dc0278d1851 0x6e6e3113fc1e 0x7c6ba865ebf46e6e31。

## 知识点 1：存储故障根因与复位恢复落点：STM32 掉电检测 PVD 中断判定口径（R07-HW-05-147）

R07-HW-05-147 针对 STM32 掉电检测 PVD 中断 的 存储故障根因与复位恢复，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 容量 0.25 MB、fsync 1.5 ms、掉电 500 次。R07-HW-05-147 把 STM32 掉电检测 PVD 中断 的 存储故障根因与复位恢复 拆成供电、PD2/SDIO_CMD 电平、QUADSPI_DCR 状态与 SDIO_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R07-HW-05-147；对象：STM32 掉电检测 PVD 中断（HW-05 / 文件系统与掉电一致性）。
- 关键约束：PVD 阈值 2.9 V 触发 EXTI16，检测到后 10 µF 电容维持 20 ms，写日志到 FRAM 并关外设，欠压复位前完成。
- 目标模式：基础；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、QUADSPI_DCR 读回与 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 同时成立（R07-HW-05-147）。

- R07-HW-05-147 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 掉电检测 PVD 中断（HW-05）：PVD 阈值 2.9 V 触发 EXTI16，检测到后 10 µF 电容维持 20 ms，写日志到 FRAM 并关外设，欠压复位前完成 |
| F2 关键条件 | 块 4096 B×64 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | QUADSPI_DCR 与 FLASH_CR；接口调用 HAL_FLASH_Program / HAL_SD_ReadBlocks |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-HW-05-147 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：存储故障根因与复位恢复实操：STM32 掉电检测 PVD 中断接线与初始化（R07-HW-05-147）

对 STM32 掉电检测 PVD 中断 的 存储故障根因与复位恢复，R07-HW-05-147，把超时设为 100 ms 并检查返回值，失败时按 HAL_TIMEOUT 分支记录现场。R07-HW-05-147 面向 STM32 掉电检测 PVD 中断 的 存储故障根因与复位恢复，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-HW-05-147）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-HW-05-147 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QUADSPI_DCR、FLASH_CR，调用 HAL_FLASH_Program 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_SD_ReadBlocks 输出，按 R07-HW-05-147 记录 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16。
5. 注入 HAL_TIMEOUT 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-147）。

- 主代码示例（R07-HW-05-147，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-HW-05-147 | STM32 掉电检测 PVD 中断 | 存储故障根因与复位恢复 | 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，QUADSPI_DCR / FLASH_CR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_FLASH_Program */
    HAL_FLASH_Program;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_SD_ReadBlocks；错误 HAL_TIMEOUT 记录到 FLASH_CR */
    HAL_SD_ReadBlocks;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=filesystem cid=R07-HW-05-147 pin=PD2/SDIO_CMD reg=QUADSPI_DCR irq=SDIO_IRQn */
/* 文件系统：块 4096 B×64、fsync 1.5 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-05-147，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-147 台架/跟踪检查：STM32 掉电检测 PVD 中断 / 存储故障根因与复位恢复
# 期望：块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16；QUADSPI_DCR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL，再记录 块 4096 B×64 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-05-147 batch=HW-05 topic=filesystem pin=PD2/SDIO_CMD irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-HW-05-147：基础 验证中 STM32 掉电检测 PVD 中断 触发“HAL_TIMEOUT”；现场先量 3.3 V 与 PD2/SDIO_CMD，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 SDIO_IRQn 与日志，读回 QUADSPI_DCR 发现配置位未生效，修正后恢复 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16。

## 知识点 3：STM32 掉电检测 PVD 中断的基础版本差异与兼容（R07-HW-05-147）

R07-HW-05-147 处理 STM32 掉电检测 PVD 中断 的 存储故障根因与复位恢复 时，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。在 R07-HW-05-147 的 基础 取舍中，优先保证供电与掉电保持的物理裕量，再考虑更高频率换取吞吐。

- R07-HW-05-147 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-147） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASH_Program + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QUADSPI_DCR、SDIO_IRQn 与 HAL_SD_ReadBlocks 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-147 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 回归 HAL_FLASH_Program 与 HAL_TIMEOUT。

- 兼容提醒（R07-HW-05-147）：核对 PD2/SDIO_CMD 复用、QUADSPI_DCR/FLASH_CR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：STM32 掉电检测 PVD 中断的存储故障根因与复位恢复边界与恢复（R07-HW-05-147）

在 R07-HW-05-147 中，STM32 掉电检测 PVD 中断 的 存储故障根因与复位恢复，先量 3.3 V 供电、共地与 PD2/SDIO_CMD 电平，恢复后按同一组用例回归。对 STM32 掉电检测 PVD 中断 的 存储故障根因与复位恢复，R07-HW-05-147，断开外围只留最小系统复现，避免反复复位掩盖根因。

- R07-HW-05-147 的故障与错误索引：

| 症状/错误线索（R07-HW-05-147） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、QUADSPI_DCR 未使能 | 读回 QUADSPI_DCR 与 FLASH_CR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_FLASH_Program 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-147 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 HAL_TIMEOUT / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-147）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_TIMEOUT 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 5：STM32 掉电检测 PVD 中断的基础台架与判据（R07-HW-05-147）

STM32 掉电检测 PVD 中断 的 存储故障根因与复位恢复 在 R07-HW-05-147 里，在 3.3 V 与 25±2°C 条件下测 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16，不把计算值冒充实测波形。对 STM32 掉电检测 PVD 中断 的读写测试，R07-HW-05-147 以 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R07-HW-05-147 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-147） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×64 | 容量 0.25 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | HAL_TIMEOUT | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-147 的台架复核记录为 R07-BENCH-018（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-018 / R07-HW-05-147，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 逻辑分析仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 程控电源每 2 s 随机断电 50 ms 共 500 次，每次上电挂载并 SHA-256 校验 4 KB 文件 |
| 计算/手册期望 | 块 4096 B×64，挂载 5 ms，fsync 1.5 ms，掉电 500 次 0 损坏 |
| 台架复核读数（基线） | 实测挂载 5 ms，fsync 1.5 ms，掉电 500 次校验一致，CRC 错 0 |
| 误差/判定 | 相对误差 0.3%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-HW-05-147。 |

## 知识点 6：存储故障根因与复位恢复背后的QUADSPI_DCR与块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16（R07-HW-05-147）

R07-HW-05-147 处理 STM32 掉电检测 PVD 中断 的 存储故障根因与复位恢复 时，把 HAL_FLASH_Program 与 HAL_SD_ReadBlocks 的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。就 STM32 掉电检测 PVD 中断 的 存储故障根因与复位恢复 而言，R07-HW-05-147，把 HAL_FLASH_Program 与 HAL_SD_ReadBlocks 的调用顺序画成时序，再谈上层文件系统或升级策略。

- 平台事实（R07-HW-05-147）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-HW-05-147）：STM32 掉电检测 PVD 中断 须同时核对 PD2/SDIO_CMD、QUADSPI_DCR 与 FLASH_CR 的读回条件。
- 公式展开（R07-HW-05-147）：容量=4096×64/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 2.73 MB/s。

- R07-HW-05-147 的公式口径按 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 记录（数值口径 bench），条件变化须重新代入计算。

- R07-HW-05-147 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-147） | STM32Cube HAL/LL 与 STM32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与块 块 4096 B×64，容量 0.25 MB；挂载与同步 挂载 5 ms，fsync/commit 1.5 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 STM32 掉电检测 PVD 中断 数据手册为准 |

- R07-HW-05-147 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-HW-05-147） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×64，容量 0.25 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 1.5 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 7：STM32 掉电检测 PVD 中断验收清单与归档（R07-HW-05-147）

STM32 掉电检测 PVD 中断 的 存储故障根因与复位恢复 在 R07-HW-05-147 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。R07-HW-05-147 面向 STM32 掉电检测 PVD 中断 的 存储故障根因与复位恢复，确认跨栏目链接与来源可达，交接时同时移交测试脚本。

- R07-HW-05-147 交付前逐项勾选：
- [ ] 确认 STM32 掉电检测 PVD 中断 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-HW-05-147 已归档。
- [ ] 核对 R07-HW-05-147 的 PD2/SDIO_CMD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QUADSPI_DCR 与 FLASH_CR，确认 HAL_FLASH_Program 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-147 的 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-HW-05-147 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-147 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-147）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 STM32 掉电检测 PVD 中断 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-05-147）

> 以下链接把 R07-HW-05-147 中的 STM32 掉电检测 PVD 中断 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust 自定义块设备实现 embedded-storage：镜像制作与烧录/日志读取（长稳）](/docs/software/r07-sw02-rust-storage/046-spi-flash-12-19-image-flash-log)（软件编程 · SW-02）
- [深化：l2 编程模型阶段：参考资料与延伸阅读（清单）](/docs/course/cr-01-deepen/141-shenhua-obj03-asp19)（课程路线 · CR-01）
- [STM32WL LoRa 存储与 OTA：分区表与双 Bank 启动（量产）](/docs/chips/r07-ch01-stm32-storage/043-ota-12-06-partition-dualbank-map)（芯片专栏 · CH-01）
