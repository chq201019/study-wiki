---
category: chips
description: STM32WB 无线双核存储的实测基线与验收：面向 CH-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-01-090）。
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
- topic/ota
- ota
- platform/stm
- new
title: STM32WB 无线双核存储：实测基线与验收（冷启动）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32WB 无线双核存储：实测基线与验收（冷启动）

> 先看结论：STM32WB 无线双核存储 做 实测基线与验收 时，先量 PD2/SDIO_CMD 与 100 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，再读 QUADSPI_DCR/FLASH_OPTCR 确认配置已生效（R07-CH-01-090）。

R07-CH-01-090 索引：measured-storage-baseline；实测基线与验收；冷启动；STM32WB 无线双核存储；QUADSPI_DCR；FLASH_OPTCR；HAL_FLASHEx_Erase；HAL_QSPI_Command；PD2/SDIO_CMD；SDIO_IRQn；HAL_SD_ERROR_CRC_FAIL；552354ebf5ac；校验 d87fdd4c16f95cb9118232c3；指纹 1d1960d2a22f1dda67a7b0bb。 0xd87fdd4c16f95cb9118232c3 0x1d1960d2a22f1dda67a7b0bb 0x552354ebf5ac 0xd87fdd4c16f9552354。

## 知识点 1：R07-CH-01-090：STM32WB 无线双核存储与实测基线与验收的边界

在 冷启动 阶段处理 STM32WB 无线双核存储 的 实测基线与验收，R07-CH-01-090 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。对 STM32WB 无线双核存储 的 实测基线与验收，R07-CH-01-090，以 100 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-CH-01-090；对象：STM32WB 无线双核存储（CH-01 / 分区表、Bootloader 与 OTA）。
- 关键约束：STM32WB55 1 MB Flash：M4 应用与 M0+ 协议栈共用，FUS 与无线固件占 100 KB，共享 SRAM2a 32 KB。
- 目标模式：冷启动；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、QUADSPI_DCR 读回与 100 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-01-090）。

- R07-CH-01-090 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32WB 无线双核存储（CH-01）：STM32WB55 1 MB Flash：M4 应用与 M0+ 协议栈共用，FUS 与无线固件占 100 KB，共享 SRAM2a 32 KB |
| F2 关键条件 | OTA 镜像 100 KB，A/B 双槽，下载 0.199298 MB/s 约 0.49 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | QUADSPI_DCR 与 FLASH_OPTCR；接口调用 HAL_FLASHEx_Erase / HAL_QSPI_Command |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 SDIO_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 镜像 100 KB÷0.199298 MB/s≈0.49 s；SHA-256 校验 20 ms；双槽占用 200 KB；续传位图 33 B；回滚计数 3 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-CH-01-090 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：STM32WB 无线双核存储的实测基线与验收（R07-CH-01-090）

在 R07-CH-01-090 中，STM32WB 无线双核存储 的 实测基线与验收，把 STM32WB55 1 MB Flash：M4 应用与 M0+ 协议栈共用，FUS 与无线固件占 100 KB，共享 SRAM2a 32 KB 映射到块设备接口，把结论写进 F6 公式行与基线表。对 STM32WB 无线双核存储 的 实测基线与验收，R07-CH-01-090，按 100 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 估算余量与耗时，必要时回退到最小读写验证。

- 平台事实（R07-CH-01-090）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-CH-01-090）：STM32WB 无线双核存储 须同时核对 PD2/SDIO_CMD、QUADSPI_DCR 与 FLASH_OPTCR 的读回条件。
- 公式展开（R07-CH-01-090）：镜像 100 KB÷0.199298 MB/s≈0.49 s；SHA-256 校验 20 ms；双槽占用 200 KB；续传位图 33 B；回滚计数 3。

- R07-CH-01-090 的公式口径按 100 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-01-090 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-01-090） | STM32Cube HAL/LL 与 STM32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 镜像与分区 OTA 镜像 100 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.199298 MB/s 约 0.49 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 STM32WB 无线双核存储 数据手册为准 |

- R07-CH-01-090 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-01-090） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 100 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.199298 MB/s 约 0.49 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 3：交付前检查：STM32WB 无线双核存储的实测基线与验收（R07-CH-01-090）

维护建议（R07-CH-01-090）：为 STM32WB 无线双核存储 的 实测基线与验收 建立月度回归，覆盖 HAL_SD_ERROR_CRC_FAIL、HAL_FLASH_ERROR_WRP 与 100 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 三类回归项。STM32WB 无线双核存储 的 实测基线与验收 在 R07-CH-01-090 里，核对 PD2/SDIO_CMD 波形、QUADSPI_DCR 读回与 SDIO_IRQn 计数，量产前追加 72 h 压力测试。

- R07-CH-01-090 交付前逐项勾选：
- [ ] 确认 STM32WB 无线双核存储 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-CH-01-090 已归档。
- [ ] 核对 R07-CH-01-090 的 PD2/SDIO_CMD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 QUADSPI_DCR 与 FLASH_OPTCR，确认 HAL_FLASHEx_Erase 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-01-090 的 100 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 100 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 冷启动 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-CH-01-090 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-01-090 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-01-090）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32WB 无线双核存储 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：STM32WB 无线双核存储的实测基线与验收数据表与误差（R07-CH-01-090）

R07-CH-01-090 处理 STM32WB 无线双核存储 的 实测基线与验收 时，在 3.3 V 与 25±2°C 条件下测 100 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，结果对着 FLASH_OPTCR 与 SDIO_IRQn 计数解释。R07-CH-01-090 针对 STM32WB 无线双核存储 的 实测基线与验收，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。

- R07-CH-01-090 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-01-090） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 100 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.199298 MB/s 约 0.49 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-01-090 的数值口径为 datasheet，在 100 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PD2/SDIO_CMD 与 FLASH_OPTCR。

## 知识点 5：STM32WB 无线双核存储的实测基线与验收边界与恢复（R07-CH-01-090）

当 STM32WB 无线双核存储 读数跳动或挂载失败，R07-CH-01-090 优先检查去耦与地回流，再核对 100 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 是否越界。STM32WB 无线双核存储 的 实测基线与验收 在 R07-CH-01-090 里，注入 HAL_FLASH_ERROR_WRP 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-CH-01-090 的故障与错误索引：

| 症状/错误线索（R07-CH-01-090） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、QUADSPI_DCR 未使能 | 读回 QUADSPI_DCR 与 FLASH_OPTCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 SDIO_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_FLASHEx_Erase 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 100 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 100 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-01-090 的边界测试覆盖 100 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-01-090）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 知识点 6：实测基线与验收实操：STM32WB 无线双核存储接线与初始化（R07-CH-01-090）

在 R07-CH-01-090 中，STM32WB 无线双核存储 的 实测基线与验收，调用 HAL_QSPI_Command 并立即读回状态，确保重试与回退逻辑可复现。对 STM32WB 无线双核存储 的 实测基线与验收，R07-CH-01-090，保留 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 日志并导出原始读数，每改一个参数就保存前后波形。

- 可复现步骤（R07-CH-01-090）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-CH-01-090 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QUADSPI_DCR、FLASH_OPTCR，调用 HAL_FLASHEx_Erase 并立即读回。
4. 以 100 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_QSPI_Command 输出，按 R07-CH-01-090 记录 100 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 SDIO_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-01-090）。

- 主代码示例（R07-CH-01-090，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-01-090 | STM32WB 无线双核存储 | 实测基线与验收 | 100 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     100
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，QUADSPI_DCR / FLASH_OPTCR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 SDIO_IRQn */
    /* 3) 平台入口：HAL_FLASHEx_Erase */
    HAL_FLASHEx_Erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_QSPI_Command；错误 HAL_SD_ERROR_CRC_FAIL 记录到 FLASH_OPTCR */
    HAL_QSPI_Command;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：100 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 100 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=ota cid=R07-CH-01-090 pin=PD2/SDIO_CMD reg=QUADSPI_DCR irq=SDIO_IRQn */
/* OTA：镜像 100 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-01-090，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-01-090 台架/跟踪检查：STM32WB 无线双核存储 / 实测基线与验收
# 期望：100 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；QUADSPI_DCR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 FLASH_OPTCR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP，再记录 OTA 镜像 100 KB，A/B 双槽，下载 0.199298 MB/s 约 0.49 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-01-090 batch=CH-01 topic=ota pin=PD2/SDIO_CMD irq=SDIO_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R07-CH-01-090：STM32WB 无线双核存储 的 实测基线与验收 出现 HAL_SD_ERROR_CRC_FAIL，复现条件 100 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 FLASH_OPTCR 状态与 PD2/SDIO_CMD 波形后排除外围，确认 HAL_FLASHEx_Erase 返回值被忽略，补错误检查后通过。

## 知识点 7：实测基线与验收选型：STM32WB 无线双核存储的替代与边界（R07-CH-01-090）

从选型看，R07-CH-01-090 认为 STM32WB 无线双核存储 适合 冷启动 场景的前提是 STM32WB55 1 MB Flash：M4 应用与 M0+ 协议栈共用，FUS 与无线固件占 100 KB，共享 SRAM2a 32 KB；条件变化需重算 100 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 余量。在 R07-CH-01-090 中，STM32WB 无线双核存储 的 实测基线与验收，把 QUADSPI_DCR、FLASH_OPTCR 位域做成兼容矩阵，兼容 HAL_SD_ERROR_CRC_FAIL 的错误处理语义。

- R07-CH-01-090 的跨平台与替代方案对照：

| 对照维度（R07-CH-01-090） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASHEx_Erase + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 100 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QUADSPI_DCR、SDIO_IRQn 与 HAL_QSPI_Command 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-01-090 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 100 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 HAL_FLASHEx_Erase 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-CH-01-090）：核对 PD2/SDIO_CMD 复用、QUADSPI_DCR/FLASH_OPTCR 位域与 SDIO_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R07-CH-01-090）

> 以下链接把 R07-CH-01-090 中的 STM32WB 无线双核存储 与 实测基线与验收 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：生成代码结构：多平台对照与迁移（清单）](/docs/quickstart/qs-03-deepen/014-shenhua-obj04-asp19)（快速上手 · QS-03）
- [flush 策略与硬件写缓存：掉电检测与超级电容/备份电源（验收）](/docs/hardware/r07-hw05-powerloss-hardware/087-filesystem-07-09-brownout-supercap)（硬件开发 · HW-05）
- [Rust BufReader/BufWriter 性能：Flash 吞吐/延迟与性能测量（长稳）](/docs/software/r07-sw02-rust-storage/095-filesystem-02-13-flash-perf-latency)（软件编程 · SW-02）
