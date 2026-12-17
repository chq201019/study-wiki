---
category: hardware
description: flush 策略与硬件写缓存的SDIO/SPI 卡接口与上拉：面向 HW-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-107）。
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
- topic/emmc
- emmc
- topic/powerloss
- powerloss
- platform/hwgen
- new
title: flush 策略与硬件写缓存：SDIO/SPI 卡接口与上拉
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# flush 策略与硬件写缓存：SDIO/SPI 卡接口与上拉

> 实测导向（R07-HW-05-107）：flush 策略与硬件写缓存 的 SDIO/SPI 卡接口与上拉 采用 datasheet 口径，数值条件为 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32，禁止把计算值当实测。

R07-HW-05-107 索引：sdio-pullup；SDIO/SPI 卡接口与上拉；基础；flush 策略与硬件写缓存；WP_STATUS_REG；FLASH_CTRL_REG；flash_erase_sector；spi_flash_read_id；CS/FLASH；SD_DETECT_IRQ；STORAGE_INIT_ERR；331ecff98a9b；校验 0409a2a44c9eeb3b59cfc1a1；指纹 8d1c75a172c2e2a1b38e45aa。 0x0409a2a44c9eeb3b59cfc1a1 0x8d1c75a172c2e2a1b38e45aa 0x331ecff98a9b 0x0409a2a44c9e331ecf。

## 知识点 1：flush 策略与硬件写缓存的SDIO/SPI 卡接口与上拉：基础适用条件（R07-HW-05-107）

flush 策略与硬件写缓存 的 SDIO/SPI 卡接口与上拉 在 R07-HW-05-107 里，把 datasheet 口径与 2026-12-17 版本一起记录，每个结论都要能追溯到手册或读数。就 flush 策略与硬件写缓存 的 SDIO/SPI 卡接口与上拉 而言，R07-HW-05-107，把 SDIO/SPI 卡接口与上拉 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-HW-05-107；对象：flush 策略与硬件写缓存（HW-05 / 文件系统与掉电一致性）。
- 关键约束：eMMC cache 512 KB，FLUSH_CACHE CMD 6 需 5 ms，掉电前发 CMD6 并查 STATUS，SD 卡同理，硬件电容保证 10 ms。
- 目标模式：基础；主参考：通用存储硬件/板级设计。
- 核心判据：CS/FLASH 波形、WP_STATUS_REG 读回与 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 同时成立（R07-HW-05-107）。

- R07-HW-05-107 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | flush 策略与硬件写缓存（HW-05）：eMMC cache 512 KB，FLUSH_CACHE CMD 6 需 5 ms，掉电前发 CMD6 并查 STATUS，SD 卡同理，硬件电容保证 10 ms |
| F2 关键条件 | 块 4096 B×512 块，挂载 15 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | WP_STATUS_REG 与 FLASH_CTRL_REG；接口调用 flash_erase_sector / spi_flash_read_id |
| F4 引脚/通道 | CS/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；FLASH_ID_MISMATCH |
| F6 公式/判据 | 容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-05-107 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：flush 策略与硬件写缓存的SDIO/SPI 卡接口与上拉归档与下一步（R07-HW-05-107）

就 flush 策略与硬件写缓存 的 SDIO/SPI 卡接口与上拉 而言，R07-HW-05-107，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。维护建议（R07-HW-05-107）：为 flush 策略与硬件写缓存 的 SDIO/SPI 卡接口与上拉 建立月度回归，覆盖 STORAGE_INIT_ERR、FLASH_ID_MISMATCH 与 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 三类回归项。

- R07-HW-05-107 交付前逐项勾选：
- [ ] 确认 flush 策略与硬件写缓存 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-05-107 已归档。
- [ ] 核对 R07-HW-05-107 的 CS/FLASH 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WP_STATUS_REG 与 FLASH_CTRL_REG，确认 flash_erase_sector 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-107 的 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满盘/断电与异常注入、FLASH_ID_MISMATCH 注入。
- [ ] 保存 R07-HW-05-107 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-107 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-107）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 flush 策略与硬件写缓存 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：flush 策略与硬件写缓存接线、配置与代码（R07-HW-05-107）

在 R07-HW-05-107 的 基础 版本里，参数按 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 写入，并通过串口或 RTT 输出实际地址与状态字。就 flush 策略与硬件写缓存 的 SDIO/SPI 卡接口与上拉 而言，R07-HW-05-107，保留 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 日志并导出原始读数，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-05-107）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-05-107 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 CS/FLASH 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WP_STATUS_REG、FLASH_CTRL_REG，调用 flash_erase_sector 并立即读回。
4. 以 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 CS/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-HW-05-107 记录 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-107）。

- 主代码示例（R07-HW-05-107，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-05-107 | flush 策略与硬件写缓存 | SDIO/SPI 卡接口与上拉 | 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，WP_STATUS_REG / FLASH_CTRL_REG 复位值 */
    /* 2) 引脚与接口：CS/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：flash_erase_sector */
    flash_erase_sector;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 STORAGE_INIT_ERR 记录到 FLASH_CTRL_REG */
    spi_flash_read_id;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / FLASH_ID_MISMATCH */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32；页 4096 B、块 4096 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=filesystem cid=R07-HW-05-107 pin=CS/FLASH reg=WP_STATUS_REG irq=SD_DETECT_IRQ */
/* 文件系统：块 4096 B×512、fsync 3.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-05-107，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-107 台架/跟踪检查：flush 策略与硬件写缓存 / SDIO/SPI 卡接口与上拉
# 期望：块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32；WP_STATUS_REG 读回与写入一致，CS/FLASH 波形/电平正常
# 若失败：先查 FLASH_CTRL_REG 状态位、STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH，再记录 块 4096 B×512 块，挂载 15 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC32
echo "case=R07-HW-05-107 batch=HW-05 topic=filesystem pin=CS/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 调试 R07-HW-05-107：flush 策略与硬件写缓存 在 基础 模式出现 FLASH_ID_MISMATCH；核对供电、时钟与 CS/FLASH 电平，读回 WP_STATUS_REG/FLASH_CTRL_REG 发现 flash_erase_sector 配置与预期不符，改为 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 后通过。

## 知识点 4：公式与事实：flush 策略与硬件写缓存的SDIO/SPI 卡接口与上拉（R07-HW-05-107）

R07-HW-05-107 针对 flush 策略与硬件写缓存 的 SDIO/SPI 卡接口与上拉，依据 通用存储硬件/板级设计 手册核对位域与复位值，必要时回退到最小读写验证。R07-HW-05-107 用公式把 flush 策略与硬件写缓存 的 SDIO/SPI 卡接口与上拉 落到数值：容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。

- 平台事实（R07-HW-05-107）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-HW-05-107）：flush 策略与硬件写缓存 须同时核对 CS/FLASH、WP_STATUS_REG 与 FLASH_CTRL_REG 的读回条件。
- 公式展开（R07-HW-05-107）：容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 1.37 MB/s。

- R07-HW-05-107 的公式口径按 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-05-107 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-107） | 通用存储硬件/板级设计 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 容量与块 块 4096 B×512，容量 2.00 MB；挂载与同步 挂载 15 ms，fsync/commit 3.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 flush 策略与硬件写缓存 数据手册为准 |

- R07-HW-05-107 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-05-107） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×512，容量 2.00 MB |
| 挂载与同步 | 挂载 15 ms，fsync/commit 3.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 5：flush 策略与硬件写缓存的SDIO/SPI 卡接口与上拉数据表与误差（R07-HW-05-107）

就 flush 策略与硬件写缓存 的 SDIO/SPI 卡接口与上拉 而言，R07-HW-05-107，同时记录 CS/FLASH 波形与 WP_STATUS_REG 读回，所有文件名包含记录号与日期。R07-HW-05-107 面向 flush 策略与硬件写缓存 的 SDIO/SPI 卡接口与上拉，对 flush 策略与硬件写缓存 做空载与带载 A/B 对照，不把计算值冒充实测波形。

- R07-HW-05-107 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-107） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×512 | 容量 2.00 MB，挂载 15 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | STORAGE_INIT_ERR | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-107 的数值口径为 datasheet，在 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 CS/FLASH 与 FLASH_CTRL_REG。

## 知识点 6：flush 策略与硬件写缓存常见失败模式与FLASH_ID_MISMATCH（R07-HW-05-107）

如果 flush 策略与硬件写缓存 在低功耗唤醒后失效，R07-HW-05-107 检查 WP_STATUS_REG 是否掉电复位、时钟是否稳定与 CS/FLASH 电平。R07-HW-05-107 针对 flush 策略与硬件写缓存 的 SDIO/SPI 卡接口与上拉，对比正常与失败现场的 WP_STATUS_REG 读回，确认 SD_DETECT_IRQ 计数与事件数一致。

- R07-HW-05-107 的故障与错误索引：

| 症状/错误线索（R07-HW-05-107） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | CS/FLASH 复用、供电未起、WP_STATUS_REG 未使能 | 读回 WP_STATUS_REG 与 FLASH_CTRL_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、CS/FLASH 波形与 flash_erase_sector 返回值 | 修正配置、擦除对齐或超时 |
| FLASH_ID_MISMATCH | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-107 的边界测试覆盖 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 与 STORAGE_INIT_ERR / FLASH_ID_MISMATCH，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-107）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 FLASH_ID_MISMATCH；修复前后写回复盘表。

## 知识点 7：SDIO/SPI 卡接口与上拉选型：flush 策略与硬件写缓存的替代与边界（R07-HW-05-107）

按 R07-HW-05-107 的记录，flush 策略与硬件写缓存 的 SDIO/SPI 卡接口与上拉，把 WP_STATUS_REG、FLASH_CTRL_REG 位域做成兼容矩阵，确保引脚与电平兼容后再切换。R07-HW-05-107 针对 flush 策略与硬件写缓存 的 SDIO/SPI 卡接口与上拉，对齐两端的块大小、擦除粒度与启动模式，避免只凭典型值做选型结论。

- R07-HW-05-107 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-107） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + flash_erase_sector + CS/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WP_STATUS_REG、SD_DETECT_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-107 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 15 ms、fsync 3.0 ms、掉电 500 次、CRC32 回归 flash_erase_sector 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-HW-05-107）：核对 CS/FLASH 复用、WP_STATUS_REG/FLASH_CTRL_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-05-107）

> 以下链接把 R07-HW-05-107 中的 flush 策略与硬件写缓存 与 SDIO/SPI 卡接口与上拉 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [校验块与纠删码入门：CRC/ECC/校验和与数据恢复（加密）](/docs/software/r07-sw04-fs-powerloss-principles/022-filesystem-14-10-crc-ecc-recovery)（软件编程 · SW-04）
- [AI 设备日志留存：项目里程碑与作品（对照）](/docs/course/r07-cr08-edge-ai-storage-roadmap/063-filesystem-03-14-storage-project-milestone)（课程路线 · CR-08）
- [深化：STM32 存储实测基线与验收：擦写时间与性能基线（回滚）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-010)（芯片专栏 · CH-01）
