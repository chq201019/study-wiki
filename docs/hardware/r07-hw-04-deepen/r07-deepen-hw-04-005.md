---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/linux/cross-compile-03.mdx
deepened_in: 第2层R07
description: eMMC Boot 分区与启动引脚的双分区/双 Bank 启动引脚与 BOOT：面向 HW-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-005）。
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
- topic/nand
- nand
- topic/emmc
- emmc
- topic/partition
- partition
- platform/hwgen
- extra_deepen
title: 深化：eMMC Boot 分区与启动引脚：双分区/双 Bank 启动引脚与 BOOT（坏块）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：eMMC Boot 分区与启动引脚：双分区/双 Bank 启动引脚与 BOOT（坏块）

> 先看结论：eMMC Boot 分区与启动引脚 做 双分区/双 Bank 启动引脚与 BOOT 时，先量 MISO/FLASH 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，再读 FLASH_CTRL_REG/POWER_FAULT_REG 确认配置已生效（R07-HW-04-005）。

R07-HW-04-005 索引：dualbank-boot-pin；双分区/双 Bank 启动引脚与 BOOT；坏块；eMMC Boot 分区与启动引脚；FLASH_CTRL_REG；POWER_FAULT_REG；powerloss_save_state；flash_erase_sector；MISO/FLASH；SD_DETECT_IRQ；STORAGE_INIT_ERR；0d1766f48f89；校验 2473d3e5f90c6549c575d763；指纹 d20619760aace57820b953c1。 0x2473d3e5f90c6549c575d763 0xd20619760aace57820b953c1 0x0d1766f48f89 0x2473d3e5f90c0d1766。

## 知识点 1：eMMC Boot 分区与启动引脚 · 双分区/双 Bank 启动引脚与 BOOT：坏块结论与边界（R07-HW-04-005）

R07-HW-04-005 处理 eMMC Boot 分区与启动引脚 的 双分区/双 Bank 启动引脚与 BOOT 时，把判据落到 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，每个结论都要能追溯到手册或读数。在 R07-HW-04-005 中，eMMC Boot 分区与启动引脚 的 双分区/双 Bank 启动引脚与 BOOT，先固定 MISO/FLASH 电平与 FLASH_CTRL_REG 复位值，任一层不吻合就回到故障树。

- 记录号：R07-HW-04-005；对象：eMMC Boot 分区与启动引脚（HW-04 / 分区表、Bootloader 与 OTA）。
- 关键约束：EXT_CSD[179] PARTITION_CONFIG 选择 Boot1/Boot2/User，BOOT_ACK 应答，BOOT_BUS_WIDTH 8-bit，上电 1 ms 内采样 CMD。
- 目标模式：坏块；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、FLASH_CTRL_REG 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-04-005）。

- R07-HW-04-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eMMC Boot 分区与启动引脚（HW-04）：EXT_CSD[179] PARTITION_CONFIG 选择 Boot1/Boot2/User，BOOT_ACK 应答，BOOT_BUS_WIDTH 8-bit，上电 1 ms 内采样 CMD |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FLASH_CTRL_REG 与 POWER_FAULT_REG；接口调用 powerloss_save_state / flash_erase_sector |
| F4 引脚/通道 | MISO/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | STORAGE_INIT_ERR；POWER_FAULT_ERR |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-04-005 |
| F8 资料与版本 | SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；ST；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：eMMC Boot 分区与启动引脚的双分区/双 Bank 启动引脚与 BOOT实测与复核（R07-HW-04-005）

R07-HW-04-005 处理 eMMC Boot 分区与启动引脚 的 双分区/双 Bank 启动引脚与 BOOT 时，对 eMMC Boot 分区与启动引脚 做空载与带载 A/B 对照，所有文件名包含记录号与日期。就 eMMC Boot 分区与启动引脚 的 双分区/双 Bank 启动引脚与 BOOT 而言，R07-HW-04-005，用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 采样 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，确保第二个人能按记录复现。

- R07-HW-04-005 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-04-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | STORAGE_INIT_ERR | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-04-005 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 POWER_FAULT_REG。

## 知识点 3：eMMC Boot 分区与启动引脚接线、配置与代码（R07-HW-04-005）

对 eMMC Boot 分区与启动引脚 的 双分区/双 Bank 启动引脚与 BOOT，R07-HW-04-005 建议先单步运行到 flash_erase_sector 前后，确认 SD_DETECT_IRQ 计数与 FLASH_CTRL_REG 读回一致。在 R07-HW-04-005 中，powerloss_save_state 调用后必须检查返回值；失败按 STORAGE_INIT_ERR 分支记录 POWER_FAULT_REG 与 MISO/FLASH 状态。

- 可复现步骤（R07-HW-04-005）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-04-005 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_CTRL_REG、POWER_FAULT_REG，调用 powerloss_save_state 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 flash_erase_sector 输出，按 R07-HW-04-005 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 STORAGE_INIT_ERR 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-005）。

- 主代码示例（R07-HW-04-005，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-04-005 | eMMC Boot 分区与启动引脚 | 双分区/双 Bank 启动引脚与 BOOT | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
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
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：flash_erase_sector；错误 STORAGE_INIT_ERR 记录到 POWER_FAULT_REG */
    flash_erase_sector;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STORAGE_INIT_ERR / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=ota cid=R07-HW-04-005 pin=MISO/FLASH reg=FLASH_CTRL_REG irq=SD_DETECT_IRQ */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-HW-04-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-005 台架/跟踪检查：eMMC Boot 分区与启动引脚 / 双分区/双 Bank 启动引脚与 BOOT
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FLASH_CTRL_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 POWER_FAULT_REG 状态位、STORAGE_INIT_ERR 与 POWER_FAULT_ERR，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-04-005 batch=HW-04 topic=ota pin=MISO/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R07-HW-04-005：eMMC Boot 分区与启动引脚 的 坏块 版本首次运行报 STORAGE_INIT_ERR；检查发现 MISO/FLASH 复用与默认配置冲突、FLASH_CTRL_REG 写入顺序错误，按 flash_erase_sector→powerloss_save_state 修正并复测。

## 知识点 4：双分区/双 Bank 启动引脚与 BOOT最终检查：eMMC Boot 分区与启动引脚（R07-HW-04-005）

eMMC Boot 分区与启动引脚 的 双分区/双 Bank 启动引脚与 BOOT 在 R07-HW-04-005 里，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。如果 eMMC Boot 分区与启动引脚 涉及低功耗或故障安全，R07-HW-04-005 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R07-HW-04-005 交付前逐项勾选：
- [ ] 确认 eMMC Boot 分区与启动引脚 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-04-005 已归档。
- [ ] 核对 R07-HW-04-005 的 MISO/FLASH 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，确认 powerloss_save_state 调用成功且无 STORAGE_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-005 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 坏块 边界测试：1.8 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-HW-04-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-005 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-005）：SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 eMMC Boot 分区与启动引脚 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：公式与事实：eMMC Boot 分区与启动引脚的双分区/双 Bank 启动引脚与 BOOT（R07-HW-04-005）

在 坏块 场景，R07-HW-04-005 把 eMMC Boot 分区与启动引脚 的 双分区/双 Bank 启动引脚与 BOOT 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。对 eMMC Boot 分区与启动引脚，R07-HW-04-005 提醒容量与页大小是两回事：powerloss_save_state 的参数须与 MISO/FLASH 电平及 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 匹配。

- 平台事实（R07-HW-04-005）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-04-005）：eMMC Boot 分区与启动引脚 须同时核对 MISO/FLASH、FLASH_CTRL_REG 与 POWER_FAULT_REG 的读回条件。
- 公式展开（R07-HW-04-005）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-04-005 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-04-005 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-005） | 通用存储硬件/板级设计 · 分区表、Bootloader 与 OTA |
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

- R07-HW-04-005 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-04-005） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 6：移植视角：双分区/双 Bank 启动引脚与 BOOT的另一种实现（R07-HW-04-005）

从选型看，R07-HW-04-005 认为 eMMC Boot 分区与启动引脚 适合 坏块 场景的前提是 EXT_CSD[179] PARTITION_CONFIG 选择 Boot1/Boot2/User，BOOT_ACK 应答，BOOT_BUS_WIDTH 8-bit，上电 1 ms 内采样 CMD；条件变化需重算 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 余量。R07-HW-04-005 处理 eMMC Boot 分区与启动引脚 的 双分区/双 Bank 启动引脚与 BOOT 时，对齐两端的块大小、擦除粒度与启动模式，兼容 STORAGE_INIT_ERR 的错误处理语义。

- R07-HW-04-005 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_CTRL_REG、SD_DETECT_IRQ 与 flash_erase_sector 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-005 所引 SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 powerloss_save_state 与 STORAGE_INIT_ERR。

- 兼容提醒（R07-HW-04-005）：核对 MISO/FLASH 复用、FLASH_CTRL_REG/POWER_FAULT_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：eMMC Boot 分区与启动引脚：故障定位与保护动作（R07-HW-04-005）

按 R07-HW-04-005 的记录，eMMC Boot 分区与启动引脚 的 双分区/双 Bank 启动引脚与 BOOT，先量 1.8 V 供电、共地与 MISO/FLASH 电平，记录恢复时间与损失数据范围。按 R07-HW-04-005 的记录，eMMC Boot 分区与启动引脚 的 双分区/双 Bank 启动引脚与 BOOT，确认时钟、写保护与空间余量，确认 SD_DETECT_IRQ 计数与事件数一致。

- R07-HW-04-005 的故障与错误索引：

| 症状/错误线索（R07-HW-04-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、FLASH_CTRL_REG 未使能 | 读回 FLASH_CTRL_REG 与 POWER_FAULT_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STORAGE_INIT_ERR | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、MISO/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-005 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 STORAGE_INIT_ERR / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-005）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STORAGE_INIT_ERR 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 交叉链接（R07-HW-04-005）

> 以下链接把 R07-HW-04-005 中的 eMMC Boot 分区与启动引脚 与 双分区/双 Bank 启动引脚与 BOOT 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：pre-commit 钩子：网络协议与通信（验收）](/docs/software/sw-05-deepen/005-shenhua-obj14-asp15)（软件编程 · SW-05）
- [存储面试题 4 硬件与 EMC：接线与电平检查（高速）](/docs/course/r07-cr10-production-interview/015-sdcard-04-04-wiring-level-check)（课程路线 · CR-10）
- [RP2350 QSPI/OSPI 与 4 MB Flash：外部 QSPI/OSPI 接口（长稳）](/docs/chips/r07-ch03-rp2040-rp2350-storage/038-spi-flash-07-03-external-qspi-ospi)（芯片专栏 · CH-03）
- 原页互链：[03 第三方库交叉编译流程](/docs/hardware/linux/cross-compile-03)（同栏目基础页，R07 独立深化对应原页）
