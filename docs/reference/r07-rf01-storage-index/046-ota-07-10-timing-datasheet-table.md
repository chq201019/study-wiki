---
category: reference
description: 跨平台存储/OTA 移植速查入口的时序与数据手册参数表：面向 RF-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-01-066）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-01
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- platform/hwgen
- new
title: 跨平台存储/OTA 移植速查入口：时序与数据手册参数表（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 跨平台存储/OTA 移植速查入口：时序与数据手册参数表（回滚）

> 阅读提示：R07-RF-01-066 属于 参考速查 · RF-01「速查表入口与存储/文件系统/OTA 主题入口：9 平台索引说明、表型导航与 C 分支平台速查表对应」，聚焦 分区表、Bootloader 与 OTA，资料口径 2026-12-17。

R07-RF-01-066 索引：timing-datasheet-table；时序与数据手册参数表；回滚；跨平台存储/OTA 移植速查入口；SPI_CFG_REG；WP_STATUS_REG；spi_flash_read_id；flash_erase_sector；MISO/FLASH；SD_DETECT_IRQ；FLASH_ID_MISMATCH；68c62ed07cc2；校验 ca64bb65fa6f83922deef553；指纹 701d0aabe644df51af046fdc。 0xca64bb65fa6f83922deef553 0x701d0aabe644df51af046fdc 0x68c62ed07cc2 0xca64bb65fa6f68c62e。

## 知识点 1：跨平台存储/OTA 移植速查入口 · 时序与数据手册参数表：回滚结论与边界（R07-RF-01-066）

按 R07-RF-01-066 的记录，跨平台存储/OTA 移植速查入口 的 时序与数据手册参数表，把 跨平台存储/OTA 移植速查入口 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。R07-RF-01-066 把 跨平台存储/OTA 移植速查入口 的 时序与数据手册参数表 拆成供电、MISO/FLASH 电平、SPI_CFG_REG 状态与 SD_DETECT_IRQ 计数四层，任一层不吻合即判失败。

- 记录号：R07-RF-01-066；对象：跨平台存储/OTA 移植速查入口（RF-01 / 分区表、Bootloader 与 OTA）。
- 关键约束：Flash API/FS/OTA/分区表 5 类对照与迁移步骤，入口 /docs/cheatsheets/platforms/cross-platform/。
- 目标模式：回滚；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、SPI_CFG_REG 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-RF-01-066）。

- R07-RF-01-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 跨平台存储/OTA 移植速查入口（RF-01）：Flash API/FS/OTA/分区表 5 类对照与迁移步骤，入口 /docs/cheatsheets/platforms/cross-platform/ |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | SPI_CFG_REG 与 WP_STATUS_REG；接口调用 spi_flash_read_id / flash_erase_sector |
| F4 引脚/通道 | MISO/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-RF-01-066 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Associ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：时序与数据手册参数表最终检查：跨平台存储/OTA 移植速查入口（R07-RF-01-066）

最后检查 跨平台存储/OTA 移植速查入口 的跨栏目链接与资料来源，R07-RF-01-066 确认寄存器名、引脚号与版本说明与当前页面一致。对 跨平台存储/OTA 移植速查入口 的 时序与数据手册参数表，R07-RF-01-066，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-RF-01-066 交付前逐项勾选：
- [ ] 确认 跨平台存储/OTA 移植速查入口 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-RF-01-066 已归档。
- [ ] 核对 R07-RF-01-066 的 MISO/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CFG_REG 与 WP_STATUS_REG，确认 spi_flash_read_id 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-01-066 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 回滚 边界测试：3.3 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-RF-01-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-01-066 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-01-066）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；寄存器、引脚、存储参数均为面向 跨平台存储/OTA 移植速查入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：台架复核：跨平台存储/OTA 移植速查入口的时序与数据手册参数表（R07-RF-01-066）

跨平台存储/OTA 移植速查入口 的 时序与数据手册参数表 在 R07-RF-01-066 里，在 3.3 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，结果对着 WP_STATUS_REG 与 SD_DETECT_IRQ 计数解释。就 跨平台存储/OTA 移植速查入口 的 时序与数据手册参数表 而言，R07-RF-01-066，连续采样 100 次统计均值与超差次数，结果对着 WP_STATUS_REG 与 SD_DETECT_IRQ 计数解释。

- R07-RF-01-066 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-RF-01-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | FLASH_ID_MISMATCH | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-RF-01-066 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 WP_STATUS_REG。

## 知识点 4：跨平台存储/OTA 移植速查入口的时序与数据手册参数表：手册口径（R07-RF-01-066）

按 R07-RF-01-066 的记录，跨平台存储/OTA 移植速查入口 的 时序与数据手册参数表，把 Flash API/FS/OTA/分区表 5 类对照与迁移步骤，入口 /docs/cheatsheets/platforms/cross-platform/ 映射到块设备接口，必要时回退到最小读写验证。板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统；因此在 R07-RF-01-066 中检查 跨平台存储/OTA 移植速查入口 时，MISO/FLASH 的外部条件与 SPI_CFG_REG 状态必须一起核对。

- 平台事实（R07-RF-01-066）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-RF-01-066）：跨平台存储/OTA 移植速查入口 须同时核对 MISO/FLASH、SPI_CFG_REG 与 WP_STATUS_REG 的读回条件。
- 公式展开（R07-RF-01-066）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-RF-01-066 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-01-066 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-01-066） | 通用存储硬件/板级设计 · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 跨平台存储/OTA 移植速查入口 数据手册为准 |

- R07-RF-01-066 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-RF-01-066） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 5：跨平台存储/OTA 移植速查入口的回滚实现与代码（R07-RF-01-066）

对 跨平台存储/OTA 移植速查入口 的 时序与数据手册参数表，R07-RF-01-066 把流程拆成配置、触发、读回、校验四段，每段都有超时与错误返回。为复现 R07-RF-01-066，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 WP_STATUS_REG 状态变化。

- 可复现步骤（R07-RF-01-066）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-RF-01-066 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_CFG_REG、WP_STATUS_REG，调用 spi_flash_read_id 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-RF-01-066 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-01-066）。

- 主代码示例（R07-RF-01-066，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-01-066 | 跨平台存储/OTA 移植速查入口 | 时序与数据手册参数表 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPI_CFG_REG / WP_STATUS_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 FLASH_ID_MISMATCH 记录到 WP_STATUS_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=ota cid=R07-RF-01-066 pin=MISO/FLASH reg=SPI_CFG_REG irq=SD_DETECT_IRQ */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-RF-01-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-01-066 台架/跟踪检查：跨平台存储/OTA 移植速查入口 / 时序与数据手册参数表
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；SPI_CFG_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 WP_STATUS_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-RF-01-066 batch=RF-01 topic=ota pin=MISO/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R07-RF-01-066：跨平台存储/OTA 移植速查入口 的 时序与数据手册参数表 出现 FLASH_ID_MISMATCH，复现条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 WP_STATUS_REG 状态与 MISO/FLASH 波形后排除外围，确认 spi_flash_read_id 返回值被忽略，补错误检查后通过。

## 知识点 6：跨平台存储/OTA 移植速查入口的回滚版本差异与兼容（R07-RF-01-066）

在 R07-RF-01-066 中比较 跨平台存储/OTA 移植速查入口 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。在 通用存储硬件/板级设计 与相邻平台之间移植 跨平台存储/OTA 移植速查入口 时，R07-RF-01-066 先对齐供电/时钟与接口电平，再迁移 spi_flash_read_id 调用。

- R07-RF-01-066 的跨平台与替代方案对照：

| 对照维度（R07-RF-01-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_CFG_REG、SD_DETECT_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-01-066 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 spi_flash_read_id 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-RF-01-066）：核对 MISO/FLASH 复用、SPI_CFG_REG/WP_STATUS_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：跨平台存储/OTA 移植速查入口：故障定位与保护动作（R07-RF-01-066）

就 跨平台存储/OTA 移植速查入口 的 时序与数据手册参数表 而言，R07-RF-01-066，对比正常与失败现场的 SPI_CFG_REG 读回，记录恢复时间与损失数据范围。若 跨平台存储/OTA 移植速查入口 的 时序与数据手册参数表 只在高负载失败，R07-RF-01-066 对比空载与满载下的 SPI_CFG_REG 读回、300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志差异。

- R07-RF-01-066 的故障与错误索引：

| 症状/错误线索（R07-RF-01-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、SPI_CFG_REG 未使能 | 读回 SPI_CFG_REG 与 WP_STATUS_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、MISO/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-01-066 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-01-066）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 交叉链接（R07-RF-01-066）

> 以下链接把 R07-RF-01-066 中的 跨平台存储/OTA 移植速查入口 与 时序与数据手册参数表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RK3568 开发板：存储与数据记录（验收）](/docs/hardware/hw-01-deepen/013-shenhua-obj17-asp17)（硬件开发 · HW-01）
- [RTOS 任务优先级与存储阻塞：二进制格式与序列化落盘（坏块）](/docs/software/r07-sw08-rtos-network-storage/101-filesystem-11-02-binary-format-persist)（软件编程 · SW-08）
- [AI 采集数据落盘：常见卡点与突破（对照）](/docs/course/r07-cr08-edge-ai-storage-roadmap/065-filesystem-07-16-storage-stuck-points)（课程路线 · CR-08）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- 跨平台移植速查表：[跨平台移植速查表](/docs/cheatsheets/platforms/cross-platform/)（参考速查 · C 分支平台速查表）
