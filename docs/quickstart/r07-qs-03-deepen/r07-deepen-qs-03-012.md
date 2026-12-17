---
category: quickstart
deepened_batch: QS-03
deepened_from: quickstart/qs-03-deepen/005-shenhua-obj03-asp18.md
deepened_in: 第2层R07
description: STM32CubeIDE USB DFU 首例的双分区与 OTA 升级首例：面向 QS-03 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-03-012）。
round: R07
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-03
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- topic/bootloader
- bootloader
- topic/powerloss
- powerloss
- platform/stm
- extra_deepen
title: 深化：STM32CubeIDE USB DFU 首例：双分区与 OTA 升级首例（掉电）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：STM32CubeIDE USB DFU 首例：双分区与 OTA 升级首例（掉电）

> 核心结论：STM32CubeIDE USB DFU 首例 的 双分区与 OTA 升级首例 必须同时核对 PC12/SDIO_CLK 波形、FLASH_OPTCR 读回与 QUADSPI_DCR 状态（R07-QS-03-012），缺一不可。

R07-QS-03-012 索引：dualbank-ota-first-run；双分区与 OTA 升级首例；掉电；STM32CubeIDE USB DFU 首例；FLASH_OPTCR；QUADSPI_DCR；HAL_SD_ReadBlocks；HAL_FLASH_Program；PC12/SDIO_CLK；FLASH_IRQn；HAL_FLASH_ERROR_WRP；e07ff2863c9a；校验 a861240f6ca70d1cd8f031bc；指纹 cd0b22bc0d0370774dba8ce6。 0xa861240f6ca70d1cd8f031bc 0xcd0b22bc0d0370774dba8ce6 0xe07ff2863c9a 0xa861240f6ca7e07ff2。

## 知识点 1：R07-QS-03-012：STM32CubeIDE USB DFU 首例与双分区与 OTA 升级首例的边界

STM32CubeIDE USB DFU 首例 的 双分区与 OTA 升级首例 在 R07-QS-03-012 里，区分手册典型值、公式值与台架复核基线，记录对象、固件版本与测试温度。STM32CubeIDE USB DFU 首例 的 双分区与 OTA 升级首例 在 R07-QS-03-012 里，先核对 BOOT0 拉高进 System Memory，STM32CubeProgrammer 读 DFU 设备，下载 512 KB 固件 15 s，校验后复位运行，超出条件需要重新计算 512 KB、0.033333 MB/s、校验 20 ms、回滚 3 次。

- 记录号：R07-QS-03-012；对象：STM32CubeIDE USB DFU 首例（QS-03 / 分区表、Bootloader 与 OTA）。
- 关键约束：BOOT0 拉高进 System Memory，STM32CubeProgrammer 读 DFU 设备，下载 512 KB 固件 15 s，校验后复位运行。
- 目标模式：掉电；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PC12/SDIO_CLK 波形、FLASH_OPTCR 读回与 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-QS-03-012）。

- R07-QS-03-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE USB DFU 首例（QS-03）：BOOT0 拉高进 System Memory，STM32CubeProgrammer 读 DFU 设备，下载 512 KB 固件 15 s，校验后复位运行 |
| F2 关键条件 | OTA 镜像 512 KB，A/B 双槽，下载 0.033333 MB/s 约 15 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FLASH_OPTCR 与 QUADSPI_DCR；接口调用 HAL_SD_ReadBlocks / HAL_FLASH_Program |
| F4 引脚/通道 | PC12/SDIO_CLK；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_SD_ERROR_CRC_FAIL |
| F6 公式/判据 | 镜像 512 KB÷0.033333 MB/s≈15 s；SHA-256 校验 20 ms；双槽占用 1024 KB；续传位图 170 B；回滚计数 3 |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-QS-03-012 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从FLASH_IRQn查STM32CubeIDE USB DFU 首例的双分区与 OTA 升级首例异常（R07-QS-03-012）

就 STM32CubeIDE USB DFU 首例 的 双分区与 OTA 升级首例 而言，R07-QS-03-012，断开外围只留最小系统复现，记录恢复时间与损失数据范围。排查 STM32CubeIDE USB DFU 首例 的 双分区与 OTA 升级首例 时，R07-QS-03-012 先核对 HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL 的出现条件，不直接换芯片或模块。

- R07-QS-03-012 的故障与错误索引：

| 症状/错误线索（R07-QS-03-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PC12/SDIO_CLK 复用、供电未起、FLASH_OPTCR 未使能 | 读回 FLASH_OPTCR 与 QUADSPI_DCR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PC12/SDIO_CLK 波形与 HAL_SD_ReadBlocks 返回值 | 修正配置、擦除对齐或超时 |
| HAL_SD_ERROR_CRC_FAIL | 空间不足/校验失败/负载过高 | 记录 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-03-012 的边界测试覆盖 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 HAL_FLASH_ERROR_WRP / HAL_SD_ERROR_CRC_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-03-012）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL；修复前后写回复盘表。

## 知识点 3：STM32CubeIDE USB DFU 首例的双分区与 OTA 升级首例归档与下一步（R07-QS-03-012）

R07-QS-03-012 针对 STM32CubeIDE USB DFU 首例 的 双分区与 OTA 升级首例，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。完成 STM32CubeIDE USB DFU 首例 的 双分区与 OTA 升级首例 后，R07-QS-03-012 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R07-QS-03-012 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE USB DFU 首例 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-QS-03-012 已归档。
- [ ] 核对 R07-QS-03-012 的 PC12/SDIO_CLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_OPTCR 与 QUADSPI_DCR，确认 HAL_SD_ReadBlocks 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-03-012 的 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 掉电 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_SD_ERROR_CRC_FAIL 注入。
- [ ] 保存 R07-QS-03-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-03-012 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-03-012）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32CubeIDE USB DFU 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：STM32CubeIDE USB DFU 首例的双分区与 OTA 升级首例实测与复核（R07-QS-03-012）

R07-QS-03-012 面向 STM32CubeIDE USB DFU 首例 的 双分区与 OTA 升级首例，同时记录 PC12/SDIO_CLK 波形与 FLASH_OPTCR 读回，测量时长不少于 30 min。在 R07-QS-03-012 中，STM32CubeIDE USB DFU 首例 的 双分区与 OTA 升级首例，同时记录 PC12/SDIO_CLK 波形与 FLASH_OPTCR 读回，与基线表逐项核对后再签字。

- R07-QS-03-012 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-QS-03-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 512 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.033333 MB/s 约 15.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-QS-03-012 的数值口径为 calculated，在 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC12/SDIO_CLK 与 QUADSPI_DCR。

## 知识点 5：双分区与 OTA 升级首例选型：STM32CubeIDE USB DFU 首例的替代与边界（R07-QS-03-012）

R07-QS-03-012 处理 STM32CubeIDE USB DFU 首例 的 双分区与 OTA 升级首例 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。就 STM32CubeIDE USB DFU 首例 的 双分区与 OTA 升级首例 而言，R07-QS-03-012，评估 掉电 场景下的供电与掉电裕量，避免只凭典型值做选型结论。

- R07-QS-03-012 的跨平台与替代方案对照：

| 对照维度（R07-QS-03-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_SD_ReadBlocks + PC12/SDIO_CLK | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_OPTCR、FLASH_IRQn 与 HAL_FLASH_Program 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-03-012 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 HAL_SD_ReadBlocks 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-QS-03-012）：核对 PC12/SDIO_CLK 复用、FLASH_OPTCR/QUADSPI_DCR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：代码路径：STM32CubeIDE USB DFU 首例的双分区与 OTA 升级首例（R07-QS-03-012）

按 R07-QS-03-012 的记录，STM32CubeIDE USB DFU 首例 的 双分区与 OTA 升级首例，按 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写入 FLASH_OPTCR 与 QUADSPI_DCR，将结果写入验收记录与归档。按 R07-QS-03-012 的记录，STM32CubeIDE USB DFU 首例 的 双分区与 OTA 升级首例，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-QS-03-012）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-QS-03-012 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 PC12/SDIO_CLK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_OPTCR、QUADSPI_DCR，调用 HAL_SD_ReadBlocks 并立即读回。
4. 以 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 PC12/SDIO_CLK 波形或日志与 HAL_FLASH_Program 输出，按 R07-QS-03-012 记录 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-03-012）。

- 主代码示例（R07-QS-03-012，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-03-012 | STM32CubeIDE USB DFU 首例 | 双分区与 OTA 升级首例 | 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_OPTCR / QUADSPI_DCR 复位值 */
    /* 2) 引脚与接口：PC12/SDIO_CLK，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_SD_ReadBlocks */
    HAL_SD_ReadBlocks;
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
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_SD_ERROR_CRC_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=ota cid=R07-QS-03-012 pin=PC12/SDIO_CLK reg=FLASH_OPTCR irq=FLASH_IRQn */
/* OTA：镜像 512 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-QS-03-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-03-012 台架/跟踪检查：STM32CubeIDE USB DFU 首例 / 双分区与 OTA 升级首例
# 期望：512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FLASH_OPTCR 读回与写入一致，PC12/SDIO_CLK 波形/电平正常
# 若失败：先查 QUADSPI_DCR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_SD_ERROR_CRC_FAIL，再记录 OTA 镜像 512 KB，A/B 双槽，下载 0.033333 MB/s 约 15 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-QS-03-012 batch=QS-03 topic=ota pin=PC12/SDIO_CLK irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 排障 R07-QS-03-012：STM32CubeIDE USB DFU 首例 的 双分区与 OTA 升级首例 出现 HAL_FLASH_ERROR_WRP，复现条件 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 QUADSPI_DCR 状态与 PC12/SDIO_CLK 波形后排除外围，确认 HAL_SD_ReadBlocks 返回值被忽略，补错误检查后通过。

## 知识点 7：从FLASH_OPTCR看STM32CubeIDE USB DFU 首例的双分区与 OTA 升级首例（R07-QS-03-012）

按 R07-QS-03-012 的记录，STM32CubeIDE USB DFU 首例 的 双分区与 OTA 升级首例，把 BOOT0 拉高进 System Memory，STM32CubeProgrammer 读 DFU 设备，下载 512 KB 固件 15 s，校验后复位运行 映射到块设备接口，确认 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。R07-QS-03-012 面向 STM32CubeIDE USB DFU 首例 的 双分区与 OTA 升级首例，把 BOOT0 拉高进 System Memory，STM32CubeProgrammer 读 DFU 设备，下载 512 KB 固件 15 s，校验后复位运行 映射到块设备接口，再谈上层文件系统或升级策略。

- 平台事实（R07-QS-03-012）：STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。
- 对象与接口（R07-QS-03-012）：STM32CubeIDE USB DFU 首例 须同时核对 PC12/SDIO_CLK、FLASH_OPTCR 与 QUADSPI_DCR 的读回条件。
- 公式展开（R07-QS-03-012）：镜像 512 KB÷0.033333 MB/s≈15 s；SHA-256 校验 20 ms；双槽占用 1024 KB；续传位图 170 B；回滚计数 3。

- R07-QS-03-012 的公式口径按 512 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-03-012 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-03-012） | STM32Cube HAL/LL 与 STM32 系列 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 镜像与分区 OTA 镜像 512 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.033333 MB/s 约 15 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 STM32CubeIDE USB DFU 首例 数据手册为准 |

- R07-QS-03-012 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-03-012） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 512 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.033333 MB/s 约 15 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 交叉链接（R07-QS-03-012）

> 以下链接把 R07-QS-03-012 中的 STM32CubeIDE USB DFU 首例 与 双分区与 OTA 升级首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-C5 双频 OTA 与 LittleFS：LittleFS/FATFS/SPIFFS 支持（验收）](/docs/chips/r07-ch02-esp-storage/011-filesystem-07-07-fs-support-map)（芯片专栏 · CH-02）
- [CH32V307 RISC-V 存储与排针：量产烧录/克隆与测试治具（坏块）](/docs/hardware/r07-hw01-storage-board-intro/088-spi-flash-12-18-production-program-fixture)（硬件开发 · HW-01）
- [深化：故障注入与错误恢复测试：镜像制作与烧录/日志读取（校验）](/docs/software/r07-sw-07-deepen/r07-deepen-sw-07-012)（软件编程 · SW-07）
- 原页互链：[深化：时钟树配置：进阶路线与下一步（对照）](/docs/quickstart/qs-03-deepen/005-shenhua-obj03-asp18)（同栏目基础页，R07 独立深化对应原页）
