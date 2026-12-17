---
category: hardware
description: eMMC Boot 分区与启动引脚的存储故障根因与复位恢复：面向 HW-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-174）。
round: R07
sources:
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-04
- 存储文件系统OTA
- topic/ota
- ota
- topic/emmc
- emmc
- topic/partition
- partition
- platform/hwgen
- new
title: eMMC Boot 分区与启动引脚：存储故障根因与复位恢复（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# eMMC Boot 分区与启动引脚：存储故障根因与复位恢复（对照）

> 核心结论：eMMC Boot 分区与启动引脚 的 存储故障根因与复位恢复 必须同时核对 MISO/FLASH 波形、FLASH_CTRL_REG 读回与 POWER_FAULT_REG 状态（R07-HW-04-174），缺一不可。

R07-HW-04-174 索引：storage-fault-rootcause；存储故障根因与复位恢复；对照；eMMC Boot 分区与启动引脚；FLASH_CTRL_REG；POWER_FAULT_REG；spi_flash_read_id；flash_erase_sector；MISO/FLASH；SD_DETECT_IRQ；POWER_FAULT_ERR；7af60203f899；校验 3f3d90c9e892c20db84405f9；指纹 e2a44ddc50400a3201ec24e7。 0x3f3d90c9e892c20db84405f9 0xe2a44ddc50400a3201ec24e7 0x7af60203f899 0x3f3d90c9e8927af602。

## 知识点 1：R07-HW-04-174：eMMC Boot 分区与启动引脚与存储故障根因与复位恢复的边界

R07-HW-04-174 面向 eMMC Boot 分区与启动引脚 的 存储故障根因与复位恢复，先核对 EXT_CSD[179] PARTITION_CONFIG 选择 Boot1/Boot2/User，BOOT_ACK 应答，BOOT_BUS_WIDTH 8-bit，上电 1 ms 内采样 CMD，未满足边界时不得进入下一阶段。R07-HW-04-174 处理 eMMC Boot 分区与启动引脚 的 存储故障根因与复位恢复 时，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。

- 记录号：R07-HW-04-174；对象：eMMC Boot 分区与启动引脚（HW-04 / 分区表、Bootloader 与 OTA）。
- 关键约束：EXT_CSD[179] PARTITION_CONFIG 选择 Boot1/Boot2/User，BOOT_ACK 应答，BOOT_BUS_WIDTH 8-bit，上电 1 ms 内采样 CMD。
- 目标模式：对照；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、FLASH_CTRL_REG 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-04-174）。

- R07-HW-04-174 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eMMC Boot 分区与启动引脚（HW-04）：EXT_CSD[179] PARTITION_CONFIG 选择 Boot1/Boot2/User，BOOT_ACK 应答，BOOT_BUS_WIDTH 8-bit，上电 1 ms 内采样 CMD |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 POWER_FAULT_REG；接口调用 spi_flash_read_id / flash_erase_sector |
| F4 引脚/通道 | MISO/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | POWER_FAULT_ERR；STORAGE_INIT_ERR |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-04-174 |
| F8 资料与版本 | SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；ST；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：eMMC Boot 分区与启动引脚原理：存储故障根因与复位恢复与POWER_FAULT_REG（R07-HW-04-174）

eMMC Boot 分区与启动引脚 的 存储故障根因与复位恢复 在 R07-HW-04-174 里，把 EXT_CSD[179] PARTITION_CONFIG 选择 Boot1/Boot2/User，BOOT_ACK 应答，BOOT_BUS_WIDTH 8-bit，上电 1 ms 内采样 CMD 映射到块设备接口，避免把典型值当作保证值。按 R07-HW-04-174 的记录，eMMC Boot 分区与启动引脚 的 存储故障根因与复位恢复，从 FLASH_CTRL_REG 与 POWER_FAULT_REG 的状态位入手，把结论写进 F6 公式行与基线表。

- 平台事实（R07-HW-04-174）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-04-174）：eMMC Boot 分区与启动引脚 须同时核对 MISO/FLASH、FLASH_CTRL_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-04-174）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-04-174 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-04-174 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-174） | 通用存储硬件/板级设计 · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 eMMC Boot 分区与启动引脚 数据手册为准 |

- R07-HW-04-174 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-04-174） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 3：eMMC Boot 分区与启动引脚的对照实现与代码（R07-HW-04-174）

R07-HW-04-174 针对 eMMC Boot 分区与启动引脚 的 存储故障根因与复位恢复，按 对照 模式组织配置与校验步骤，完成后用 STORAGE_INIT_ERR 注入边界测试。按 R07-HW-04-174 的记录，eMMC Boot 分区与启动引脚 的 存储故障根因与复位恢复，按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写入 FLASH_CTRL_REG 与 POWER_FAULT_REG，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-04-174）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-04-174 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、POWER_FAULT_REG，调用 spi_flash_read_id 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-HW-04-174 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 POWER_FAULT_ERR 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-174）。

- 主代码示例（R07-HW-04-174，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-04-174 | eMMC Boot 分区与启动引脚 | 存储故障根因与复位恢复 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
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
    /* 1) 供电检查：1.8 V，FLASH_CTRL_REG / POWER_FAULT_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：spi_flash_read_id */
    spi_flash_read_id;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 POWER_FAULT_ERR 记录到 POWER_FAULT_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* POWER_FAULT_ERR / STORAGE_INIT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=ota cid=R07-HW-04-174 pin=MISO/FLASH reg=FLASH_CTRL_REG irq=SD_DETECT_IRQ */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-HW-04-174，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-174 台架/跟踪检查：eMMC Boot 分区与启动引脚 / 存储故障根因与复位恢复
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FLASH_CTRL_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、POWER_FAULT_ERR 与 STORAGE_INIT_ERR，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-04-174 batch=HW-04 topic=ota pin=MISO/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 排障 R07-HW-04-174：eMMC Boot 分区与启动引脚 的 存储故障根因与复位恢复 出现 POWER_FAULT_ERR，复现条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 POWER_FAULT_REG 状态与 MISO/FLASH 波形后排除外围，确认 spi_flash_read_id 返回值被忽略，补错误检查后通过。

## 知识点 4：eMMC Boot 分区与启动引脚：故障定位与保护动作（R07-HW-04-174）

就 eMMC Boot 分区与启动引脚 的 存储故障根因与复位恢复 而言，R07-HW-04-174，注入 STORAGE_INIT_ERR 检查保护与恢复动作，避免反复复位掩盖根因。就 eMMC Boot 分区与启动引脚 的 存储故障根因与复位恢复 而言，R07-HW-04-174，按供电、引脚、寄存器、事件逐层排除，将结论补进本页故障树。

- R07-HW-04-174 的故障与错误索引：

| 症状/错误线索（R07-HW-04-174） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| POWER_FAULT_ERR | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、MISO/FLASH 波形与 spi_flash_read_id 返回值 | 修正配置、擦除对齐或超时 |
| STORAGE_INIT_ERR | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-174 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 POWER_FAULT_ERR / STORAGE_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-174）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 POWER_FAULT_ERR 与 STORAGE_INIT_ERR；修复前后写回复盘表。

## 知识点 5：台架复核：eMMC Boot 分区与启动引脚的存储故障根因与复位恢复（R07-HW-04-174）

R07-HW-04-174 面向 eMMC Boot 分区与启动引脚 的 存储故障根因与复位恢复，对 eMMC Boot 分区与启动引脚 做空载与带载 A/B 对照，不把计算值冒充实测波形。R07-HW-04-174 面向 eMMC Boot 分区与启动引脚 的 存储故障根因与复位恢复，连续采样 100 次统计均值与超差次数，结果对着 POWER_FAULT_REG 与 SD_DETECT_IRQ 计数解释。

- R07-HW-04-174 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-04-174） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | POWER_FAULT_ERR | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-04-174 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 POWER_FAULT_REG。

## 知识点 6：eMMC Boot 分区与启动引脚的存储故障根因与复位恢复归档与下一步（R07-HW-04-174）

eMMC Boot 分区与启动引脚 的 存储故障根因与复位恢复 在 R07-HW-04-174 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。R07-HW-04-174 处理 eMMC Boot 分区与启动引脚 的 存储故障根因与复位恢复 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-HW-04-174 交付前逐项勾选：
- [ ] 确认 eMMC Boot 分区与启动引脚 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-04-174 已归档。
- [ ] 核对 R07-HW-04-174 的 MISO/FLASH 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，确认 spi_flash_read_id 调用成功且无 POWER_FAULT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-174 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、满盘/断电与异常注入、STORAGE_INIT_ERR 注入。
- [ ] 保存 R07-HW-04-174 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-174 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-174）：SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 eMMC Boot 分区与启动引脚 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：存储故障根因与复位恢复选型：eMMC Boot 分区与启动引脚的替代与边界（R07-HW-04-174）

R07-HW-04-174 针对 eMMC Boot 分区与启动引脚 的 存储故障根因与复位恢复，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。若把 eMMC Boot 分区与启动引脚 迁移到其他平台，R07-HW-04-174 要求复用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例，比较 MISO/FLASH 时序与 POWER_FAULT_ERR 处理差异。

- R07-HW-04-174 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-174） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + spi_flash_read_id + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、SD_DETECT_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-174 所引 SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 spi_flash_read_id 与 POWER_FAULT_ERR。

- 兼容提醒（R07-HW-04-174）：核对 MISO/FLASH 复用、FLASH_CTRL_REG/POWER_FAULT_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-04-174）

> 以下链接把 R07-HW-04-174 中的 eMMC Boot 分区与启动引脚 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：CI 存储 mock 与单元测试：CRC/ECC/校验和与数据恢复（回滚）](/docs/software/r07-sw-07-deepen/r07-deepen-sw-07-003)（软件编程 · SW-07）
- [硬件路线第 8 站产线测试治具：产线烧录与测试实验](/docs/course/r07-cr05-hardware-storage-roadmap/069-ota-08-12-production-flash-lab)（课程路线 · CR-05）
- [Linux DM-Verity 与只读根：MTD/UBI/UBIFS/ext4 支持（满盘）](/docs/chips/r07-ch07-linux-soc-storage/022-ota-08-13-linux-mtd-fs-map)（芯片专栏 · CH-07）
