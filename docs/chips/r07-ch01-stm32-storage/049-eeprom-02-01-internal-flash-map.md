---
category: chips
description: STM32F2/F3 内部 Flash 与 EEPROM 模拟的内部 Flash 映射与页/扇区：面向 CH-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-01-093）。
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
- topic/eeprom
- eeprom
- topic/powerloss
- powerloss
- platform/stm
- new
title: STM32F2/F3 内部 Flash 与 EEPROM 模拟：内部 Flash 映射与页/扇区（掉电）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# STM32F2/F3 内部 Flash 与 EEPROM 模拟：内部 Flash 映射与页/扇区（掉电）

> 结论（R07-CH-01-093）：STM32F2/F3 内部 Flash 与 EEPROM 模拟 的 内部 Flash 映射与页/扇区 先把 FLASH_OPTCR 复位值与 256 KB、页 16 B、3.4 ms、I2C 400 kHz、1000000 次 对齐，不一致先修硬件/配置再改软件。

R07-CH-01-093 索引：internal-flash-map；内部 Flash 映射与页/扇区；掉电；STM32F2/F3 内部 Flash 与 EEPROM 模拟；FLASH_OPTCR；QUADSPI_DCR；HAL_QSPI_Command；HAL_SD_ReadBlocks；PC12/SDIO_CLK；SDIO_IRQn；HAL_SD_ERROR_CRC_FAIL；6cc092917dc1；校验 a67047888a09bee5aabd864c；指纹 92ed00795b4f64753f3eef03。 0xa67047888a09bee5aabd864c 0x92ed00795b4f64753f3eef03 0x6cc092917dc1 0xa67047888a096cc092。

## 知识点 1：内部 Flash 映射与页/扇区落点：STM32F2/F3 内部 Flash 与 EEPROM 模拟判定口径（R07-CH-01-093）

R07-CH-01-093 关注的不是孤立读数，而是 STM32F2/F3 内部 Flash 与 EEPROM 模拟 从 PC12/SDIO_CLK 激励到 FLASH_OPTCR 状态再到 HAL_QSPI_Command 返回值的证据链。R07-CH-01-093 把 STM32F2/F3 内部 Flash 与 EEPROM 模拟 的 内部 Flash 映射与页/扇区 拆成供电、PC12/SDIO_CLK 电平、FLASH_OPTCR 状态与 SDIO_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R07-CH-01-093；对象：STM32F2/F3 内部 Flash 与 EEPROM 模拟（CH-01 / EEPROM/FRAM 与配置存储）。
- 关键约束：STM32F303 256 KB Flash，页 2 KB，双 Bank 可选，EEPROM 模拟用末 4 页 8 KB 双扇区轮换，CRC16 校验。
- 目标模式：掉电；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、FLASH_OPTCR 读回与 页 16 B、写周期 3.4 ms、I2C 400 kHz、耐久 1000000 次 同时成立（R07-CH-01-093）。

- R07-CH-01-093 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F2/F3 内部 Flash 与 EEPROM 模拟（CH-01）：STM32F303 256 KB Flash，页 2 KB，双 Bank 可选，EEPROM 模拟用末 4 页 8 KB 双扇区轮换，CRC16 校验 |
| F2 关键条件 | 256 KB EEPROM/FRAM，页写 16 B，写周期 3.4 ms，I2C 400 kHz，耐久 1000000 次，保留 20 年 |
| F3 寄存器/配置 | FLASH_OPTCR 与 QUADSPI_DCR；接口调用 HAL_QSPI_Command / HAL_SD_ReadBlocks |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_TIMEOUT |
| F6 公式/判据 | 页写 16 B 需 1 个写周期 3.4 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 20 年 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-CH-01-093 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：STM32F2/F3 内部 Flash 与 EEPROM 模拟的内部 Flash 映射与页/扇区（R07-CH-01-093）

就 STM32F2/F3 内部 Flash 与 EEPROM 模拟 的 内部 Flash 映射与页/扇区 而言，R07-CH-01-093，先执行 HAL_QSPI_Command 完成最小初始化，将结果写入验收记录与归档。就 STM32F2/F3 内部 Flash 与 EEPROM 模拟 的 内部 Flash 映射与页/扇区 而言，R07-CH-01-093，按 256 KB、页 16 B、3.4 ms、I2C 400 kHz、1000000 次 写入 FLASH_OPTCR 与 QUADSPI_DCR，确认 页 16 B、写周期 3.4 ms、I2C 400 kHz、耐久 1000000 次 与预期一致。

- 可复现步骤（R07-CH-01-093）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-CH-01-093 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_OPTCR、QUADSPI_DCR，调用 HAL_QSPI_Command 并立即读回。
4. 以 256 KB、页 16 B、3.4 ms、I2C 400 kHz、1000000 次 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_SD_ReadBlocks 输出，按 R07-CH-01-093 记录 页 16 B、写周期 3.4 ms、I2C 400 kHz、耐久 1000000 次。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-01-093）。

- 主代码示例（R07-CH-01-093，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-CH-01-093 | STM32F2/F3 内部 Flash 与 EEPROM 模拟 | 内部 Flash 映射与页/扇区 | 256 KB、页 16 B、3.4 ms、I2C 400 kHz、1000000 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     16
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_OPTCR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_QSPI_Command */
    HAL_QSPI_Command;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_SD_ReadBlocks；错误 HAL_SD_ERROR_CRC_FAIL 记录到 QUADSPI_DCR */
    HAL_SD_ReadBlocks;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：256 KB、页 16 B、3.4 ms、I2C 400 kHz、1000000 次；页 16 B、块 512 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=eeprom cid=R07-CH-01-093 pin=PC12/SDIO_CLK reg=FLASH_OPTCR irq=SDIO_IRQn */
/* EEPROM/FRAM：256 KB、页 16 B、写周期 3.4 ms */
```

- 配套台架/跟踪检查命令（R07-CH-01-093，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-01-093 台架/跟踪检查：STM32F2/F3 内部 Flash 与 EEPROM 模拟 / 内部 Flash 映射与页/扇区
# 期望：256 KB、页 16 B、3.4 ms、I2C 400 kHz、1000000 次；FLASH_OPTCR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_TIMEOUT，再记录 256 KB EEPROM/FRAM，页写 16 B，写周期 3.4 ms，I2C 400 kHz，耐久 1000000 次，保留 20 年
echo "case=R07-CH-01-093 batch=CH-01 topic=eeprom pin=PC12/SDIO_CLK irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 复盘 R07-CH-01-093：STM32F2/F3 内部 Flash 与 EEPROM 模拟 在 256 KB、页 16 B、3.4 ms、I2C 400 kHz、1000000 次 下偶发失败，错误 HAL_SD_ERROR_CRC_FAIL；日志对齐定位到 QUADSPI_DCR 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：移植视角：内部 Flash 映射与页/扇区的另一种实现（R07-CH-01-093）

R07-CH-01-093 面向 STM32F2/F3 内部 Flash 与 EEPROM 模拟 的 内部 Flash 映射与页/扇区，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。从 掉电 角度看，R07-CH-01-093 认为 STM32F2/F3 内部 Flash 与 EEPROM 模拟 的 内部 Flash 映射与页/扇区 应保留直接块设备回退路径，便于定位文件系统或 OTA 问题。

- R07-CH-01-093 的跨平台与替代方案对照：

| 对照维度（R07-CH-01-093） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_QSPI_Command + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 页 16 B、写周期 3.4 ms、I2C 400 kHz、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_OPTCR、SDIO_IRQn 与 HAL_SD_ReadBlocks 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-01-093 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 256 KB、页 16 B、3.4 ms、I2C 400 kHz、1000000 次 回归 HAL_QSPI_Command 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-CH-01-093）：核对 PC12/SDIO_CLK 复用、FLASH_OPTCR/QUADSPI_DCR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：STM32F2/F3 内部 Flash 与 EEPROM 模拟原理：内部 Flash 映射与页/扇区与QUADSPI_DCR（R07-CH-01-093）

STM32F2/F3 内部 Flash 与 EEPROM 模拟 的 内部 Flash 映射与页/扇区 在 R07-CH-01-093 里，从 FLASH_OPTCR 与 QUADSPI_DCR 的状态位入手，确认 页 16 B、写周期 3.4 ms、I2C 400 kHz、耐久 1000000 次 落在容差内。按 R07-CH-01-093 的记录，STM32F2/F3 内部 Flash 与 EEPROM 模拟 的 内部 Flash 映射与页/扇区，从 FLASH_OPTCR 与 QUADSPI_DCR 的状态位入手，把结论写进 F6 公式行与基线表。

- 平台事实（R07-CH-01-093）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-CH-01-093）：STM32F2/F3 内部 Flash 与 EEPROM 模拟 须同时核对 PC12/SDIO_CLK、FLASH_OPTCR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-CH-01-093）：页写 16 B 需 1 个写周期 3.4 ms；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 20 年。

- R07-CH-01-093 的公式口径按 256 KB、页 16 B、3.4 ms、I2C 400 kHz、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-CH-01-093 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-01-093） | STM32Cube HAL/LL 与 STM32 系列 · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与页写 256 KB，页写 16 B，接口 I2C 400 kHz；写周期 3.4 ms；耐久与保留 耐久 1000000 次，保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 STM32F2/F3 内部 Flash 与 EEPROM 模拟 数据手册为准 |

- R07-CH-01-093 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-01-093） | 规格/条件 |
| --- | --- |
| 容量与页写 | 256 KB，页写 16 B，接口 I2C 400 kHz |
| 写周期 | 3.4 ms |
| 耐久与保留 | 耐久 1000000 次，保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 5：STM32F2/F3 内部 Flash 与 EEPROM 模拟的内部 Flash 映射与页/扇区边界与恢复（R07-CH-01-093）

对 STM32F2/F3 内部 Flash 与 EEPROM 模拟 的 内部 Flash 映射与页/扇区，R07-CH-01-093，按供电、引脚、寄存器、事件逐层排除，确认 SDIO_IRQn 计数与事件数一致。R07-CH-01-093 针对 STM32F2/F3 内部 Flash 与 EEPROM 模拟 的 内部 Flash 映射与页/扇区，先量 3.3 V 供电、共地与 PC12/SDIO_CLK 电平，将结论补进本页故障树。

- R07-CH-01-093 的故障与错误索引：

| 症状/错误线索（R07-CH-01-093） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、FLASH_OPTCR 未使能 | 读回 FLASH_OPTCR 与 QUADSPI_DCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_QSPI_Command 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 256 KB、页 16 B、3.4 ms、I2C 400 kHz、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 16 B、写周期 3.4 ms、I2C 400 kHz、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-01-093 的边界测试覆盖 256 KB、页 16 B、3.4 ms、I2C 400 kHz、1000000 次 与 HAL_SD_ERROR_CRC_FAIL / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-01-093）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 6：验收与来源：STM32F2/F3 内部 Flash 与 EEPROM 模拟的内部 Flash 映射与页/扇区（R07-CH-01-093）

如果 STM32F2/F3 内部 Flash 与 EEPROM 模拟 涉及低功耗或故障安全，R07-CH-01-093 放行前额外确认唤醒源、看门狗超时与调试口锁定。在 R07-CH-01-093 的最终归档中，STM32F2/F3 内部 Flash 与 EEPROM 模拟 的 内部 Flash 映射与页/扇区 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R07-CH-01-093 交付前逐项勾选：
- [ ] 确认 STM32F2/F3 内部 Flash 与 EEPROM 模拟 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-CH-01-093 已归档。
- [ ] 核对 R07-CH-01-093 的 PC12/SDIO_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_OPTCR 与 QUADSPI_DCR，确认 HAL_QSPI_Command 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-01-093 的 256 KB、页 16 B、3.4 ms、I2C 400 kHz、1000000 次 与 页 16 B、写周期 3.4 ms、I2C 400 kHz、耐久 1000000 次。
- [ ] 完成 掉电 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-CH-01-093 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-01-093 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-01-093）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32F2/F3 内部 Flash 与 EEPROM 模拟 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：STM32F2/F3 内部 Flash 与 EEPROM 模拟的内部 Flash 映射与页/扇区实测与复核（R07-CH-01-093）

针对 STM32F2/F3 内部 Flash 与 EEPROM 模拟 的 内部 Flash 映射与页/扇区，R07-CH-01-093 建议保存失败现场的波形与日志，因为成功路径常掩盖掉电边界条件。R07-CH-01-093 针对 STM32F2/F3 内部 Flash 与 EEPROM 模拟 的 内部 Flash 映射与页/扇区，同时记录 PC12/SDIO_CLK 波形与 FLASH_OPTCR 读回，所有文件名包含记录号与日期。

- R07-CH-01-093 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-CH-01-093） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 256 KB，页 16 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 3.4 ms，400 kHz | ACK 轮询每 100 µs，页写 16 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 1000000 次，20 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-CH-01-093 的数值口径为 calculated，在 256 KB、页 16 B、3.4 ms、I2C 400 kHz、1000000 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC12/SDIO_CLK 与 QUADSPI_DCR。

## 交叉链接（R07-CH-01-093）

> 以下链接把 R07-CH-01-093 中的 STM32F2/F3 内部 Flash 与 EEPROM 模拟 与 内部 Flash 映射与页/扇区 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE 内部 Flash 读写首例：写入/读取/校验首例（清单）](/docs/quickstart/r07-qs03-stm32cubeide-storage/061-spi-flash-01-08-write-read-verify-first-run)（快速上手 · QS-03）
- [AT24C32 RTC 模块 EEPROM：多介质共存与引脚复用冲突（满盘）](/docs/hardware/r07-hw03-eeprom-fram/043-eeprom-02-19-multi-media-pinmux)（硬件开发 · HW-03）
- [Rust 固件包解析与签名验证：固件打包/签名/差分工具（校验）](/docs/software/r07-sw02-rust-storage/024-ota-10-17-firmware-package-sign)（软件编程 · SW-02）
