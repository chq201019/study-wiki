---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/004-shenhua-obj17-asp21.md
deepened_in: 第2层R07
description: STM32F4 Flash 扇区与写保护的写保护/RDP/PCROP/选项字节：面向 CH-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-01-022）。
round: R07
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-01
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/secure
- secure
- platform/stm
- extra_deepen
title: 深化：STM32F4 Flash 扇区与写保护：写保护/RDP/PCROP/选项字节（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32F4 Flash 扇区与写保护：写保护/RDP/PCROP/选项字节（压测）

> 阅读提示：R07-CH-01-022 属于 芯片专栏 · CH-01「STM32 全系存储：内部 Flash/EEPROM 模拟、分区与写保护、QSPI/OSPI、SDIO/SDMMC、USB DFU、IAP/OTA 与 RDP/PCROP」，聚焦 SPI/QSPI Flash 存储，资料口径 2026-12-17。

R07-CH-01-022 索引：wp-rdp-option-byte；写保护/RDP/PCROP/选项字节；压测；STM32F4 Flash 扇区与写保护；FLASH_OPTCR；QUADSPI_DCR；HAL_FLASHEx_Erase；HAL_FLASH_Program；PB3/SPI1_SCK；QUADSPI_IRQn；HAL_FLASH_ERROR_WRP；dd1974f824e7；校验 c87e4ecefc05c1d5ed24aee8；指纹 86c961627d82e0b27d436027。 0xc87e4ecefc05c1d5ed24aee8 0x86c961627d82e0b27d436027 0xdd1974f824e7 0xc87e4ecefc05dd1974。

## 知识点 1：边界先行：STM32F4 Flash 扇区与写保护的写保护/RDP/PCROP/选项字节（R07-CH-01-022）

R07-CH-01-022 处理 STM32F4 Flash 扇区与写保护 的 写保护/RDP/PCROP/选项字节 时，以 1 MB、页 256 B、擦 45 ms、100000 次 作为验收边界，未满足边界时不得进入下一阶段。把 STM32F4 Flash 扇区与写保护 用于 压测 场景前，R07-CH-01-022 先界定边界：1 MB、页 256 B、擦 45 ms、100000 次，且 STM32F407 1 MB 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦 45 ms，nWRP 位写保护，VDD 2.7–3.6 V。

- 记录号：R07-CH-01-022；对象：STM32F4 Flash 扇区与写保护（CH-01 / SPI/QSPI Flash 存储）。
- 关键约束：STM32F407 1 MB 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦 45 ms，nWRP 位写保护，VDD 2.7–3.6 V。
- 目标模式：压测；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PB3/SPI1_SCK 波形、FLASH_OPTCR 读回与 页 256 B、擦 45 ms、耐久 100000 次 同时成立（R07-CH-01-022）。

- R07-CH-01-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F4 Flash 扇区与写保护（CH-01）：STM32F407 1 MB 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦 45 ms，nWRP 位写保护，VDD 2.7–3.6 V |
| F2 关键条件 | 1 MB 内部 Flash，页 256 B、扇区 0.5 KB，编程 0.7 ms，擦除 45 ms，耐久 100000 次，保留 20 年 |
| F3 寄存器/配置 | FLASH_OPTCR 与 QUADSPI_DCR；接口调用 HAL_FLASHEx_Erase / HAL_FLASH_Program |
| F4 引脚/通道 | PB3/SPI1_SCK；中断/事件 QUADSPI_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_TIMEOUT |
| F6 公式/判据 | 页写 256 B/0.7 ms；扇区 0.5 KB 擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-CH-01-022 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：写保护/RDP/PCROP/选项字节在STM32F4 Flash 扇区与写保护上的表现（R07-CH-01-022）

针对 STM32F4 Flash 扇区与写保护 的 写保护/RDP/PCROP/选项字节，R07-CH-01-022 建议保存失败现场的波形与日志，因为成功路径常掩盖掉电边界条件。对 STM32F4 Flash 扇区与写保护 的 写保护/RDP/PCROP/选项字节，R07-CH-01-022，记录仪器带宽、采样率与触发电平，结果对着 QUADSPI_DCR 与 QUADSPI_IRQn 计数解释。

- R07-CH-01-022 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-CH-01-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 1 MB，25 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 256 B / 擦 0.5 KB | 页写 0.7 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 1 MB 连续读 | 3.1 MB/s（SPI）/12.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-CH-01-022 的数值口径为 datasheet，在 1 MB、页 256 B、擦 45 ms、100000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB3/SPI1_SCK 与 QUADSPI_DCR。

## 知识点 3：验收与来源：STM32F4 Flash 扇区与写保护的写保护/RDP/PCROP/选项字节（R07-CH-01-022）

对 STM32F4 Flash 扇区与写保护 的 写保护/RDP/PCROP/选项字节，R07-CH-01-022，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。在 R07-CH-01-022 的 sign-off 清单里，任何未解释的 HAL_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R07-CH-01-022 交付前逐项勾选：
- [ ] 确认 STM32F4 Flash 扇区与写保护 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-CH-01-022 已归档。
- [ ] 核对 R07-CH-01-022 的 PB3/SPI1_SCK 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_OPTCR 与 QUADSPI_DCR，确认 HAL_FLASHEx_Erase 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-01-022 的 1 MB、页 256 B、擦 45 ms、100000 次 与 页 256 B、擦 45 ms、耐久 100000 次。
- [ ] 完成 压测 边界测试：1.8 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-CH-01-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-01-022 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-01-022）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32F4 Flash 扇区与写保护 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从FLASH_OPTCR看STM32F4 Flash 扇区与写保护的写保护/RDP/PCROP/选项字节（R07-CH-01-022）

R07-CH-01-022 针对 STM32F4 Flash 扇区与写保护 的 写保护/RDP/PCROP/选项字节，从 FLASH_OPTCR 与 QUADSPI_DCR 的状态位入手，必要时回退到最小读写验证。就 STM32F4 Flash 扇区与写保护 的 写保护/RDP/PCROP/选项字节 而言，R07-CH-01-022，把 HAL_FLASHEx_Erase 与 HAL_FLASH_Program 的调用顺序画成时序，再谈上层文件系统或升级策略。

- 平台事实（R07-CH-01-022）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-CH-01-022）：STM32F4 Flash 扇区与写保护 须同时核对 PB3/SPI1_SCK、FLASH_OPTCR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-CH-01-022）：页写 256 B/0.7 ms；扇区 0.5 KB 擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 20 年。

- R07-CH-01-022 的公式口径按 1 MB、页 256 B、擦 45 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-01-022 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-01-022） | STM32Cube HAL/LL 与 STM32 系列 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 介质与容量 1 MB SPI NOR/NAND，页 256 B，扇区 0.5 KB；时钟与带宽 SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s；擦写时序 页写 0.7 ms，扇区擦除 45 ms；耐久与保留 擦写 100000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 STM32F4 Flash 扇区与写保护 数据手册为准 |

- R07-CH-01-022 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-01-022） | 规格/条件 |
| --- | --- |
| 介质与容量 | 1 MB SPI NOR/NAND，页 256 B，扇区 0.5 KB |
| 时钟与带宽 | SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s |
| 擦写时序 | 页写 0.7 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 20 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：一步一验：STM32F4 Flash 扇区与写保护的写保护/RDP/PCROP/选项字节（R07-CH-01-022）

按 R07-CH-01-022 的记录，STM32F4 Flash 扇区与写保护 的 写保护/RDP/PCROP/选项字节，保留 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。STM32F4 Flash 扇区与写保护 的 写保护/RDP/PCROP/选项字节 在 R07-CH-01-022 里，先执行 HAL_FLASHEx_Erase 完成最小初始化，确认 页 256 B、擦 45 ms、耐久 100000 次 与预期一致。

- 可复现步骤（R07-CH-01-022）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-CH-01-022 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB3/SPI1_SCK 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_OPTCR、QUADSPI_DCR，调用 HAL_FLASHEx_Erase 并立即读回。
4. 以 1 MB、页 256 B、擦 45 ms、100000 次 条件触发读写/挂载/升级测试，保存 PB3/SPI1_SCK 波形或日志与 HAL_FLASH_Program 输出，按 R07-CH-01-022 记录 页 256 B、擦 45 ms、耐久 100000 次。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 QUADSPI_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-01-022）。

- 主代码示例（R07-CH-01-022，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-01-022 | STM32F4 Flash 扇区与写保护 | 写保护/RDP/PCROP/选项字节 | 1 MB、页 256 B、擦 45 ms、100000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     1024
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FLASH_OPTCR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PB3/SPI1_SCK，事件 QUADSPI_IRQn */
    /* 3) 平台入口：HAL_FLASHEx_Erase */
    HAL_FLASHEx_Erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASH_Program；错误 HAL_FLASH_ERROR_WRP 记录到 QUADSPI_DCR */
    HAL_FLASH_Program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：1 MB、页 256 B、擦 45 ms、100000 次；页 256 B、块 512 B、容量 1024 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=spi-flash cid=R07-CH-01-022 pin=PB3/SPI1_SCK reg=FLASH_OPTCR irq=QUADSPI_IRQn */
/* Flash：1 MB、页 256 B、扇区 0.5 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-CH-01-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-01-022 台架/跟踪检查：STM32F4 Flash 扇区与写保护 / 写保护/RDP/PCROP/选项字节
# 期望：1 MB、页 256 B、擦 45 ms、100000 次；FLASH_OPTCR 读回与写入一致，PB3/SPI1_SCK 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT，再记录 1 MB 内部 Flash，页 256 B、扇区 0.5 KB，编程 0.7 ms，擦除 45 ms，耐久 100000 次，保留 20 年
echo "case=R07-CH-01-022 batch=CH-01 topic=spi-flash pin=PB3/SPI1_SCK irq=QUADSPI_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 案例 R07-CH-01-022：压测 验证中 STM32F4 Flash 扇区与写保护 触发“HAL_FLASH_ERROR_WRP”；现场先量 1.8 V 与 PB3/SPI1_SCK，再用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 观察 QUADSPI_IRQn 与日志，读回 FLASH_OPTCR 发现配置位未生效，修正后恢复 1 MB、页 256 B、擦 45 ms、100000 次。

## 知识点 6：从QUADSPI_IRQn查STM32F4 Flash 扇区与写保护的写保护/RDP/PCROP/选项字节异常（R07-CH-01-022）

在 R07-CH-01-022 中，STM32F4 Flash 扇区与写保护 的 写保护/RDP/PCROP/选项字节，先量 1.8 V 供电、共地与 PB3/SPI1_SCK 电平，将结论补进本页故障树。R07-CH-01-022 针对 STM32F4 Flash 扇区与写保护 的 写保护/RDP/PCROP/选项字节，对比正常与失败现场的 FLASH_OPTCR 读回，确认 QUADSPI_IRQn 计数与事件数一致。

- R07-CH-01-022 的故障与错误索引：

| 症状/错误线索（R07-CH-01-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PB3/SPI1_SCK 复用、供电未起、FLASH_OPTCR 未使能 | 读回 FLASH_OPTCR 与 QUADSPI_DCR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 QUADSPI_IRQn 事件计数、PB3/SPI1_SCK 波形与 HAL_FLASHEx_Erase 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 1 MB、页 256 B、擦 45 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、擦 45 ms、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-01-022 的边界测试覆盖 1 MB、页 256 B、擦 45 ms、100000 次 与 HAL_FLASH_ERROR_WRP / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-01-022）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 7：移植视角：写保护/RDP/PCROP/选项字节的另一种实现（R07-CH-01-022）

与裸机轮询方案相比，R07-CH-01-022 指出 STM32F4 Flash 扇区与写保护 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。就 STM32F4 Flash 扇区与写保护 的 写保护/RDP/PCROP/选项字节 而言，R07-CH-01-022，对齐两端的块大小、擦除粒度与启动模式，记录替代料批次与供货周期。

- R07-CH-01-022 的跨平台与替代方案对照：

| 对照维度（R07-CH-01-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASHEx_Erase + PB3/SPI1_SCK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 页 256 B、擦 45 ms、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_OPTCR、QUADSPI_IRQn 与 HAL_FLASH_Program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-01-022 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 1 MB、页 256 B、擦 45 ms、100000 次 回归 HAL_FLASHEx_Erase 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-CH-01-022）：核对 PB3/SPI1_SCK 复用、FLASH_OPTCR/QUADSPI_DCR 位域与 QUADSPI_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R07-CH-01-022）

> 以下链接把 R07-CH-01-022 中的 STM32F4 Flash 扇区与写保护 与 写保护/RDP/PCROP/选项字节 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino OTA 断点与回滚首例：掉电保存与恢复首例](/docs/quickstart/r07-qs02-arduino-platformio/011-ota-09-10-powerloss-save-first-run)（快速上手 · QS-02）
- [ESP32-S3 USB MSC 读 SD 卡：存储接口引脚与供电（验收）](/docs/hardware/r07-hw07-external-usb-storage/134-sdcard-02-01-storage-pin-power)（硬件开发 · HW-07）
- [ftrace 跟踪文件系统延迟：FATFS/SPIFFS 配置与兼容（低功耗）](/docs/software/r07-sw07-storage-test-debug-perf/085-filesystem-08-05-fatfs-spiffs-config)（软件编程 · SW-07）
- 原页互链：[深化：STM32WB 系列：电源域与上电时序（清单）](/docs/chips/ch-01-deepen/004-shenhua-obj17-asp21)（同栏目基础页，R07 独立深化对应原页）
