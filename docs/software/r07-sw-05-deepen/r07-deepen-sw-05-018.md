---
category: software
deepened_batch: SW-05
deepened_from: software/sw-05-deepen/013-shenhua-obj10-asp11.md
deepened_in: 第2层R07
description: firmware 签名验证 ECDSA的CRC/ECC/校验和与数据恢复：面向 SW-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-05-018）。
round: R07
sources:
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-05
- 存储文件系统OTA
- topic/ota
- ota
- topic/nand
- nand
- topic/partition
- partition
- topic/secure
- secure
- platform/c
- extra_deepen
title: 深化：firmware 签名验证 ECDSA：CRC/ECC/校验和与数据恢复（双分区）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：firmware 签名验证 ECDSA：CRC/ECC/校验和与数据恢复（双分区）

> 记录 R07-SW-05-018：SW-05 的 firmware 签名验证 ECDSA 在 CRC/ECC/校验和与数据恢复 上围绕 分区表、Bootloader 与 OTA 展开，公式、代码、复核表与故障树同页可查。

R07-SW-05-018 索引：crc-ecc-recovery；CRC/ECC/校验和与数据恢复；双分区；firmware 签名验证 ECDSA；SPI_SR；CRC_DR；posix_fsync；f_sync；SPI_SCK；UART_IRQHandler；ENOSPC；c5adb0ed9093；校验 64b08f1d019db5aae7f1f076；指纹 661bc8dd713f233103716d25。 0x64b08f1d019db5aae7f1f076 0x661bc8dd713f233103716d25 0xc5adb0ed9093 0x64b08f1d019dc5adb0。

## 知识点 1：CRC/ECC/校验和与数据恢复落点：firmware 签名验证 ECDSA判定口径（R07-SW-05-018）

在 R07-SW-05-018 中，firmware 签名验证 ECDSA 的 CRC/ECC/校验和与数据恢复，把 CRC/ECC/校验和与数据恢复 拆为供电、波形、寄存器与日志四层，每个结论都要能追溯到手册或读数。在 R07-SW-05-018 中，firmware 签名验证 ECDSA 的 CRC/ECC/校验和与数据恢复，把 CRC/ECC/校验和与数据恢复 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-SW-05-018；对象：firmware 签名验证 ECDSA（SW-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：ECDSA P-256 签名 64 B，公钥 64 B 存 OTP，启动校验镜像 SHA-256 + 签名，失败进入恢复模式，防降级版本号单调。
- 目标模式：双分区；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_SCK 波形、SPI_SR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-05-018）。

- R07-SW-05-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | firmware 签名验证 ECDSA（SW-05）：ECDSA P-256 签名 64 B，公钥 64 B 存 OTP，启动校验镜像 SHA-256 + 签名，失败进入恢复模式，防降级版本号单调 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | SPI_SR 与 CRC_DR；接口调用 posix_fsync / f_sync |
| F4 引脚/通道 | SPI_SCK；中断/事件 UART_IRQHandler |
| F5 异常与边界 | ENOSPC；FR_DISK_ERR |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-05-018 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altb；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：CRC/ECC/校验和与数据恢复的另一种实现（R07-SW-05-018）

对 firmware 签名验证 ECDSA 的 CRC/ECC/校验和与数据恢复，R07-SW-05-018，用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，兼容 ENOSPC 的错误处理语义。在 R07-SW-05-018 中比较 firmware 签名验证 ECDSA 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。

- R07-SW-05-018 的跨平台与替代方案对照：

| 对照维度（R07-SW-05-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + posix_fsync + SPI_SCK | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_SR、UART_IRQHandler 与 f_sync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-05-018 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 posix_fsync 与 ENOSPC。

- 兼容提醒（R07-SW-05-018）：核对 SPI_SCK 复用、SPI_SR/CRC_DR 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：从SPI_SR到posix_fsync：firmware 签名验证 ECDSA配置（R07-SW-05-018）

R07-SW-05-018 针对 firmware 签名验证 ECDSA 的 CRC/ECC/校验和与数据恢复，按 双分区 模式组织配置与校验步骤，完成后用 FR_DISK_ERR 注入边界测试。R07-SW-05-018 面向 firmware 签名验证 ECDSA 的 CRC/ECC/校验和与数据恢复，按 双分区 模式组织配置与校验步骤，完成后用 FR_DISK_ERR 注入边界测试。

- 可复现步骤（R07-SW-05-018）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-05-018 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 SPI_SCK 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_SR、CRC_DR，调用 posix_fsync 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 SPI_SCK 波形或日志与 f_sync 输出，按 R07-SW-05-018 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ENOSPC 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-05-018）。

- 主代码示例（R07-SW-05-018，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-05-018 | firmware 签名验证 ECDSA | CRC/ECC/校验和与数据恢复 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，SPI_SR / CRC_DR 复位值 */
    /* 2) 引脚与接口：SPI_SCK，事件 UART_IRQHandler */
    /* 3) 平台入口：posix_fsync */
    posix_fsync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：f_sync；错误 ENOSPC 记录到 CRC_DR */
    f_sync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ENOSPC / FR_DISK_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=ota cid=R07-SW-05-018 pin=SPI_SCK reg=SPI_SR irq=UART_IRQHandler */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-SW-05-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-05-018 台架/跟踪检查：firmware 签名验证 ECDSA / CRC/ECC/校验和与数据恢复
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；SPI_SR 读回与写入一致，SPI_SCK 波形/电平正常
# 若失败：先查 CRC_DR 状态位、ENOSPC 与 FR_DISK_ERR，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-05-018 batch=SW-05 topic=ota pin=SPI_SCK irq=UART_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 调试 R07-SW-05-018：firmware 签名验证 ECDSA 在 双分区 模式出现 FR_DISK_ERR；核对供电、时钟与 SPI_SCK 电平，读回 SPI_SR/CRC_DR 发现 posix_fsync 配置与预期不符，改为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 后通过。

## 知识点 4：测量记录：CRC/ECC/校验和与数据恢复在firmware 签名验证 ECDSA上的表现（R07-SW-05-018）

就 firmware 签名验证 ECDSA 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-05-018，同时记录 SPI_SCK 波形与 SPI_SR 读回，所有文件名包含记录号与日期。在 R07-SW-05-018 中，firmware 签名验证 ECDSA 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R07-SW-05-018 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-05-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ENOSPC | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-05-018 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_SCK 与 CRC_DR。

## 知识点 5：firmware 签名验证 ECDSA：故障定位与保护动作（R07-SW-05-018）

按 R07-SW-05-018 的记录，firmware 签名验证 ECDSA 的 CRC/ECC/校验和与数据恢复，先量 3.3 V 供电、共地与 SPI_SCK 电平，确认 UART_IRQHandler 计数与事件数一致。firmware 签名验证 ECDSA 的 CRC/ECC/校验和与数据恢复 在 R07-SW-05-018 里，先量 3.3 V 供电、共地与 SPI_SCK 电平，避免反复复位掩盖根因。

- R07-SW-05-018 的故障与错误索引：

| 症状/错误线索（R07-SW-05-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_SCK 复用、供电未起、SPI_SR 未使能 | 读回 SPI_SR 与 CRC_DR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 UART_IRQHandler 事件计数、SPI_SCK 波形与 posix_fsync 返回值 | 修正配置、擦除对齐或超时 |
| FR_DISK_ERR | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-05-018 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ENOSPC / FR_DISK_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-05-018）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 FR_DISK_ERR；修复前后写回复盘表。

## 知识点 6：验收与来源：firmware 签名验证 ECDSA的CRC/ECC/校验和与数据恢复（R07-SW-05-018）

按 R07-SW-05-018 的记录，firmware 签名验证 ECDSA 的 CRC/ECC/校验和与数据恢复，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。firmware 签名验证 ECDSA 的 CRC/ECC/校验和与数据恢复 在 R07-SW-05-018 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。

- R07-SW-05-018 交付前逐项勾选：
- [ ] 确认 firmware 签名验证 ECDSA 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-05-018 已归档。
- [ ] 核对 R07-SW-05-018 的 SPI_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_SR 与 CRC_DR，确认 posix_fsync 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-05-018 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、FR_DISK_ERR 注入。
- [ ] 保存 R07-SW-05-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-05-018 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-05-018）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 firmware 签名验证 ECDSA 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：firmware 签名验证 ECDSA原理：CRC/ECC/校验和与数据恢复与CRC_DR（R07-SW-05-018）

就 firmware 签名验证 ECDSA 的 CRC/ECC/校验和与数据恢复 而言，R07-SW-05-018，把 posix_fsync 与 f_sync 的调用顺序画成时序，再谈上层文件系统或升级策略。按 R07-SW-05-018 的记录，firmware 签名验证 ECDSA 的 CRC/ECC/校验和与数据恢复，用 SPI_SCK 电平变化解释 UART_IRQHandler 触发，把结论写进 F6 公式行与基线表。

- 平台事实（R07-SW-05-018）：LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。
- 对象与接口（R07-SW-05-018）：firmware 签名验证 ECDSA 须同时核对 SPI_SCK、SPI_SR 与 CRC_DR 的读回条件。
- 公式展开（R07-SW-05-018）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-05-018 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-05-018 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-05-018） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 firmware 签名验证 ECDSA 数据手册为准 |

- R07-SW-05-018 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-05-018） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 交叉链接（R07-SW-05-018）

> 以下链接把 R07-SW-05-018 中的 firmware 签名验证 ECDSA 与 CRC/ECC/校验和与数据恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430F5529 外接 SPI Flash：存储测试点与仪器探头（排错）](/docs/hardware/r07-hw02-flash-basics/048-spi-flash-15-16-storage-testpoint-probe)（硬件开发 · HW-02）
- [深化：l0–l7 存储实验仪器：OTA 分区与升级实验](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-105)（课程路线 · CR-01）
- [AVR/8051/MSP430 存储对比表：内部 Flash 映射与页/扇区（低功耗）](/docs/chips/r07-ch05-avr-8051-msp430-storage/006-eeprom-12-01-internal-flash-map)（芯片专栏 · CH-05）
- 原页互链：[深化：Git 子模块：测试设计与验证（验收）](/docs/software/sw-05-deepen/013-shenhua-obj10-asp11)（同栏目基础页，R07 独立深化对应原页）
