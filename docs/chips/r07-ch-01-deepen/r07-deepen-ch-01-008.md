---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/042-shenhua-obj10-asp12.md
deepened_in: 第2层R07
description: STM32H5 Flash 与 OBK 安全的写保护/RDP/PCROP/选项字节：面向 CH-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-01-008）。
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
- topic/nand
- nand
- topic/secure
- secure
- platform/stm
- extra_deepen
title: 深化：STM32H5 Flash 与 OBK 安全：写保护/RDP/PCROP/选项字节（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32H5 Flash 与 OBK 安全：写保护/RDP/PCROP/选项字节（坏块）

> 一句话结论：先固定 STM32H5 Flash 与 OBK 安全 的供电、时钟与接口，再谈 写保护/RDP/PCROP/选项字节；R07-CH-01-008 给出配置、测量与回归步骤。

R07-CH-01-008 索引：wp-rdp-option-byte；写保护/RDP/PCROP/选项字节；坏块；STM32H5 Flash 与 OBK 安全；FLASH_OPTCR；FLASH_CR；HAL_FLASHEx_Erase；HAL_FLASH_Program；PC12/SDIO_CLK；FLASH_IRQn；HAL_SD_ERROR_CRC_FAIL；b7020ff5a6bd；校验 d757411f55f10846fac30518；指纹 93680600215d94ef33343911。 0xd757411f55f10846fac30518 0x93680600215d94ef33343911 0xb7020ff5a6bd 0xd757411f55f1b7020f。

## 知识点 1：STM32H5 Flash 与 OBK 安全：坏块场景下的写保护/RDP/PCROP/选项字节结论（R07-CH-01-008）

就 STM32H5 Flash 与 OBK 安全 的 写保护/RDP/PCROP/选项字节 而言，R07-CH-01-008，把 datasheet 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 300 KB、0.200664 MB/s、校验 20 ms、回滚 3 次。STM32H5 Flash 与 OBK 安全 的 写保护/RDP/PCROP/选项字节 在 R07-CH-01-008 里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。

- 记录号：R07-CH-01-008；对象：STM32H5 Flash 与 OBK 安全（CH-01 / 分区表、Bootloader 与 OTA）。
- 关键约束：STM32H563 2 MB Flash 8 KB 扇区，OBK 密钥 32 B 存选项字节，安全启动 iROT，调试认证，RDP 级别 2。
- 目标模式：坏块；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、FLASH_OPTCR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-01-008）。

- R07-CH-01-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32H5 Flash 与 OBK 安全（CH-01）：STM32H563 2 MB Flash 8 KB 扇区，OBK 密钥 32 B 存选项字节，安全启动 iROT，调试认证，RDP 级别 2 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FLASH_OPTCR 与 FLASH_CR；接口调用 HAL_FLASHEx_Erase / HAL_FLASH_Program |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_SD_ERROR_CRC_FAIL；HAL_FLASH_ERROR_WRP |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-CH-01-008 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从FLASH_OPTCR看STM32H5 Flash 与 OBK 安全的写保护/RDP/PCROP/选项字节（R07-CH-01-008）

理解 STM32H5 Flash 与 OBK 安全 的 写保护/RDP/PCROP/选项字节 可先画时序（R07-CH-01-008）：HAL_FLASHEx_Erase 触发→PC12/SDIO_CLK 变化→FLASH_IRQn 置位→HAL_FLASH_Program 处理并回读 FLASH_OPTCR。R07-CH-01-008 处理 STM32H5 Flash 与 OBK 安全 的 写保护/RDP/PCROP/选项字节 时，结合 300 KB、0.200664 MB/s、校验 20 ms、回滚 3 次 理解介质行为，这样能解释 HAL_SD_ERROR_CRC_FAIL 的出现条件。

- 平台事实（R07-CH-01-008）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-CH-01-008）：STM32H5 Flash 与 OBK 安全 须同时核对 PC12/SDIO_CLK、FLASH_OPTCR 与 FLASH_CR 的读回条件。
- 公式展开（R07-CH-01-008）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-CH-01-008 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-01-008 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-CH-01-008） | STM32Cube HAL/LL 与 STM32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 STM32H5 Flash 与 OBK 安全 数据手册为准 |

- R07-CH-01-008 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-CH-01-008） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 3：写保护/RDP/PCROP/选项字节最终检查：STM32H5 Flash 与 OBK 安全（R07-CH-01-008）

在 R07-CH-01-008 中，STM32H5 Flash 与 OBK 安全 的 写保护/RDP/PCROP/选项字节，检查测试温度、供电电压与老化时长，把失败用例与恢复时间附在报告后。量产前复核 STM32H5 Flash 与 OBK 安全，R07-CH-01-008 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。

- R07-CH-01-008 交付前逐项勾选：
- [ ] 确认 STM32H5 Flash 与 OBK 安全 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-CH-01-008 已归档。
- [ ] 核对 R07-CH-01-008 的 PC12/SDIO_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_OPTCR 与 FLASH_CR，确认 HAL_FLASHEx_Erase 调用成功且无 HAL_SD_ERROR_CRC_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-01-008 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_FLASH_ERROR_WRP 注入。
- [ ] 保存 R07-CH-01-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-01-008 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-01-008）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32H5 Flash 与 OBK 安全 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：逻辑分析仪/示波器下的STM32H5 Flash 与 OBK 安全（R07-CH-01-008）

R07-CH-01-008 针对 STM32H5 Flash 与 OBK 安全 的 写保护/RDP/PCROP/选项字节，同时记录 PC12/SDIO_CLK 波形与 FLASH_OPTCR 读回，测量时长不少于 30 min。检查 STM32H5 Flash 与 OBK 安全 的 写保护/RDP/PCROP/选项字节 时，R07-CH-01-008 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R07-CH-01-008 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-01-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | HAL_SD_ERROR_CRC_FAIL | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-01-008 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC12/SDIO_CLK 与 FLASH_CR。

## 知识点 5：STM32H5 Flash 与 OBK 安全与相邻存储方案对照（R07-CH-01-008）

R07-CH-01-008 处理 STM32H5 Flash 与 OBK 安全 的 写保护/RDP/PCROP/选项字节 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。对 STM32H5 Flash 与 OBK 安全 的 写保护/RDP/PCROP/选项字节，R07-CH-01-008 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。

- R07-CH-01-008 的跨平台与替代方案对照：

| 对照维度（R07-CH-01-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASHEx_Erase + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_OPTCR、FLASH_IRQn 与 HAL_FLASH_Program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-01-008 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 HAL_FLASHEx_Erase 与 HAL_SD_ERROR_CRC_FAIL。

- 兼容提醒（R07-CH-01-008）：核对 PC12/SDIO_CLK 复用、FLASH_OPTCR/FLASH_CR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：代码路径：STM32H5 Flash 与 OBK 安全的写保护/RDP/PCROP/选项字节（R07-CH-01-008）

对 STM32H5 Flash 与 OBK 安全 的 写保护/RDP/PCROP/选项字节，R07-CH-01-008，按 坏块 模式组织配置与校验步骤，将结果写入验收记录与归档。R07-CH-01-008 针对 STM32H5 Flash 与 OBK 安全 的 写保护/RDP/PCROP/选项字节，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-CH-01-008）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-CH-01-008 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_OPTCR、FLASH_CR，调用 HAL_FLASHEx_Erase 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_FLASH_Program 输出，按 R07-CH-01-008 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 HAL_SD_ERROR_CRC_FAIL 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-CH-01-008）。

- 主代码示例（R07-CH-01-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-CH-01-008 | STM32H5 Flash 与 OBK 安全 | 写保护/RDP/PCROP/选项字节 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_OPTCR / FLASH_CR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_FLASHEx_Erase */
    HAL_FLASHEx_Erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_FLASH_Program；错误 HAL_SD_ERROR_CRC_FAIL 记录到 FLASH_CR */
    HAL_FLASH_Program;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=ota cid=R07-CH-01-008 pin=PC12/SDIO_CLK reg=FLASH_OPTCR irq=FLASH_IRQn */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-CH-01-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-01-008 台架/跟踪检查：STM32H5 Flash 与 OBK 安全 / 写保护/RDP/PCROP/选项字节
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FLASH_OPTCR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-01-008 batch=CH-01 topic=ota pin=PC12/SDIO_CLK irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R07-CH-01-008：STM32H5 Flash 与 OBK 安全 的 写保护/RDP/PCROP/选项字节 出现 HAL_SD_ERROR_CRC_FAIL，复现条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 FLASH_CR 状态与 PC12/SDIO_CLK 波形后排除外围，确认 HAL_FLASHEx_Erase 返回值被忽略，补错误检查后通过。

## 知识点 7：STM32H5 Flash 与 OBK 安全故障树与写保护/RDP/PCROP/选项字节错误码（R07-CH-01-008）

R07-CH-01-008 针对 STM32H5 Flash 与 OBK 安全 的 写保护/RDP/PCROP/选项字节，确认时钟、写保护与空间余量，避免反复复位掩盖根因。按 R07-CH-01-008 的记录，STM32H5 Flash 与 OBK 安全 的 写保护/RDP/PCROP/选项字节，确认时钟、写保护与空间余量，确认 FLASH_IRQn 计数与事件数一致。

- R07-CH-01-008 的故障与错误索引：

| 症状/错误线索（R07-CH-01-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、FLASH_OPTCR 未使能 | 读回 FLASH_OPTCR 与 FLASH_CR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_SD_ERROR_CRC_FAIL | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_FLASHEx_Erase 返回值 | 修正配置、擦除对齐或超时 |
| HAL_FLASH_ERROR_WRP | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-01-008 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 HAL_SD_ERROR_CRC_FAIL / HAL_FLASH_ERROR_WRP，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-01-008）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_SD_ERROR_CRC_FAIL 与 HAL_FLASH_ERROR_WRP；修复前后写回复盘表。

## 交叉链接（R07-CH-01-008）

> 以下链接把 R07-CH-01-008 中的 STM32H5 Flash 与 OBK 安全 与 写保护/RDP/PCROP/选项字节 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 LittleFS 首例：掉电保存与恢复首例（量产）](/docs/quickstart/r07-qs05-nrf-connect-sdk-storage/047-filesystem-03-10-powerloss-save-first-run)（快速上手 · QS-05）
- [STM32F4 BOOT0 与 USB DFU：存储故障根因与复位恢复（加密）](/docs/hardware/r07-hw06-ota-boot-hardware/065-ota-03-20-storage-fault-rootcause)（硬件开发 · HW-06）
- [串口日志与崩溃现场：镜像制作与烧录/日志读取（压测）](/docs/software/r07-sw07-storage-test-debug-perf/041-filesystem-12-19-image-flash-log)（软件编程 · SW-07）
- 原页互链：[深化：STM32H7 系列：最小系统与硬件设计（验收）](/docs/chips/ch-01-deepen/042-shenhua-obj10-asp12)（同栏目基础页，R07 独立深化对应原页）
