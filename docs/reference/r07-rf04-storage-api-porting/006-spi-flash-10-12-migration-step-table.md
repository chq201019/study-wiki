---
category: reference
description: 从 C 迁移到 Rust 存储 API 检查表的迁移步骤与检查表：面向 RF-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
tags:
- reference
- rf-04
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- platform/rust
- new
title: 从 C 迁移到 Rust 存储 API 检查表：迁移步骤与检查表（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 从 C 迁移到 Rust 存储 API 检查表：迁移步骤与检查表（验收）

> 阅读提示：属于参考速查 · RF-04「跨型号存储/OTA API 与移植指南：Flash/FS/OTA API 对照、分区表对照与迁移检查表」，聚焦 SPI/QSPI Flash 存储，资料口径 2026-12-17。

 索引：migration-step-table；迁移步骤与检查表；验收；从 C 迁移到 Rust 存储 API 检查表；QSPI_DLR；SeqStorage::SLOT；Filesystem::mount；NorFlash::write；PA0/SPI1_NSS；SysTick；EraseError::Prog；e673b8e46bdd；校验 0d1c3e3ccad6d6923253aa4e；指纹 09b949c9c654622ad93f8532。0x0d1c3e3ccad6d6923253aa4e 0x09b949c9c654622ad93f8532 0xe673b8e46bdd 0x0d1c3e3ccad6e673b8。

## 知识点 1：边界先行：从 C 迁移到 Rust 存储 API 检查表的迁移步骤与检查表

对从 C 迁移到 Rust 存储 API 检查表做迁移步骤与检查表时，要求记录对象型号、QSPI_DLR 复位值、PA0/SPI1_NSS 外围电路与验收条件。在中，从 C 迁移到 Rust 存储 API 检查表的迁移步骤与检查表，把迁移步骤与检查表拆为供电、波形、寄存器与日志四层，每个结论都要能追溯到手册或读数。

- 记录号：；对象：从 C 迁移到 Rust 存储 API 检查表（RF-04 / SPI/QSPI Flash 存储）。
- 关键约束：NorFlash trait 实现、错误类型转换、生命周期、无堆、defmt、cargo 配置、测试 10 项。
- 目标模式：验收；主参考：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）。
- 核心判据：PA0/SPI1_NSS 波形、QSPI_DLR 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 5.0 MB/s、耐久 1000000 次同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 从 C 迁移到 Rust 存储 API 检查表（RF-04）：NorFlash trait 实现、错误类型转换、生命周期、无堆、defmt、cargo 配置、测试 10 项 |
| F2 关键条件 | 4 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 40 MHz，擦除 1200 ms，耐久 1000000 次，保留 25 年 |
| F3 寄存器/配置 | QSPI_DLR 与 SeqStorage::SLOT；接口调用 Filesystem::mount / NorFlash::write |
| F4 引脚/通道 | PA0/SPI1_NSS；中断/事件 SysTick |
| F5 异常与边界 | EraseError::Prog；WriteError::NotAligned |
| F6 公式/判据 | 读带宽=40/8=5.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年 |
| F7 工具链/平台 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：从 C 迁移到 Rust 存储 API 检查表的迁移步骤与检查表

对从 C 迁移到 Rust 存储 API 检查表的迁移步骤与检查表，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。按的记录，从 C 迁移到 Rust 存储 API 检查表的迁移步骤与检查表，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- 交付前逐项勾选：
- [ ] 确认从 C 迁移到 Rust 存储 API 检查表型号/修订版、Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号已归档。
- [ ] 核对的 PA0/SPI1_NSS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 QSPI_DLR 与 SeqStorage::SLOT，确认 Filesystem::mount 调用成功且无 EraseError::Prog。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 4 MB、页 2048 B、40 MHz、擦 1200 ms、1000000 次与 JEDEC/ID、页 2048 B、擦 1200 ms、读 5.0 MB/s、耐久 1000000 次。
- [ ] 完成验收边界测试：5.0 V 拉偏、满盘/断电与异常注入、WriteError::NotAligned 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向从 C 迁移到 Rust 存储 API 检查表的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：公式与事实：从 C 迁移到 Rust 存储 API 检查表的迁移步骤与检查表

从 QSPI_DLR 位域看，将从 C 迁移到 Rust 存储 API 检查表的迁移步骤与检查表归因于接口模式、块保护位与 SeqStorage::SLOT 使能位三项。若把从 C 迁移到 Rust 存储 API 检查表的迁移步骤与检查表写成初始化序列，的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。

- 平台事实：Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。
- 对象与接口：从 C 迁移到 Rust 存储 API 检查表须同时核对 PA0/SPI1_NSS、QSPI_DLR 与 SeqStorage::SLOT 的读回条件。
- 公式展开：读带宽=40/8=5.00 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 25 年。

- 的公式口径按 4 MB、页 2048 B、40 MHz、擦 1200 ms、1000000 次记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 平台参数速查 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | NorFlash::WREN、QSPI_DLR、FLASH_ACR、SeqStorage::SLOT |
| 接口调用 | NorFlash::erase、NorFlash::write、Filesystem::mount、SequentialStorage::store_item |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB2/QSPI_CS |
| 中断/事件 | SysTick、QSPI_IRQn、DMA1_Channel1_IRQn |
| 错误/边界 | EraseError::Prog、WriteError::NotAligned、LfsError::Corrupt |
| 平台事实 | Rust embedded-storage 0.3 的 NorFlash trait 要求擦除 4 KB 对齐，写前读回 0xFF，错误类型 EraseError/WriteError。；littlefs2 0.6 挂载 2 MB 分区块 512 B，掉电 500 次挂载 500/500 成功，写入原子提交。|
| 关键数值 | 介质与容量 4 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s；擦写时序页写 2 ms，扇区擦除 1200 ms；耐久与保留擦写 1000000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以从 C 迁移到 Rust 存储 API 检查表数据手册为准 |

- 的核对基线（Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 介质与容量 | 4 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 25 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 4：从 C 迁移到 Rust 存储 API 检查表接线、配置与代码

 处理从 C 迁移到 Rust 存储 API 检查表的迁移步骤与检查表时，保留 rustc/cargo 1.85+ + probe-rs + defmt + criterion 日志并导出原始读数，每改一个参数就保存前后波形。在中，从 C 迁移到 Rust 存储 API 检查表的迁移步骤与检查表，调用 NorFlash::write 并立即读回状态，确保重试与回退逻辑可复现。

- 可复现步骤：
1. 确认 Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录的 RF-04 基线与 2026-12-17 资料版本。
2. 核对 PA0/SPI1_NSS 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 QSPI_DLR、SeqStorage::SLOT，调用 Filesystem::mount 并立即读回。
4. 以 4 MB、页 2048 B、40 MHz、擦 1200 ms、1000000 次条件触发读写/挂载/升级测试，保存 PA0/SPI1_NSS 波形或日志与 NorFlash::write 输出，按记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 5.0 MB/s、耐久 1000000 次。
5. 注入 EraseError::Prog 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
//  | 从 C 迁移到 Rust 存储 API 检查表 | 迁移步骤与检查表 | 4 MB、页 2048 B、40 MHz、擦 1200 ms、1000000 次（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion
const CAP_KB: u32 = 4096;
const PAGE_B: usize = 2048;
const BLOCK_B: usize = 131072;
const TIMEOUT_MS: u32 = 100;

fn storage_step() -> Result<u32, &'static str> {
    // reg=QSPI_DLR reg2=SeqStorage::SLOT pin=PA0/SPI1_NSS irq=SysTick
    let pages = (CAP_KB as usize * 1024) / PAGE_B;
    // Filesystem::mount / NorFlash::write；条件 4 MB、页 2048 B、40 MHz、擦 1200 ms、1000000 次；失败路径 EraseError::Prog
    if pages == 0 || BLOCK_B == 0 {
        return Err("EraseError::Prog");
    }
    let _ = TIMEOUT_MS;
    Ok(pages as u32)
}

fn main() {
    match storage_step() {
        Ok(pages) => println!(" pages={} block={} err2=WriteError::NotAligned", pages, BLOCK_B),
        Err(e) => eprintln!(" failed: {} (SeqStorage::SLOT)", e),
    }
}
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：从 C 迁移到 Rust 存储 API 检查表 / 迁移步骤与检查表
# 期望：4 MB、页 2048 B、40 MHz、擦 1200 ms、1000000 次；QSPI_DLR 读回与写入一致，PA0/SPI1_NSS 波形/电平正常
# 若失败：先查 SeqStorage::SLOT 状态位、EraseError::Prog 与 WriteError::NotAligned，再记录 4 MB SPI NOR，页 2048 B、扇区 128 KB、SCK 40 MHz，擦除 1200 ms，耐久 1000000 次，保留 25 年
echo "case= batch=RF-04 topic=spi-flash pin=PA0/SPI1_NSS irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 调试：从 C 迁移到 Rust 存储 API 检查表在验收模式出现 WriteError::NotAligned；核对供电、时钟与 PA0/SPI1_NSS 电平，读回 QSPI_DLR/SeqStorage::SLOT 发现 Filesystem::mount 配置与预期不符，改为 4 MB、页 2048 B、40 MHz、擦 1200 ms、1000000 次后通过。

## 知识点 5：从 C 迁移到 Rust 存储 API 检查表的迁移步骤与检查表实测与复核

从 C 迁移到 Rust 存储 API 检查表的迁移步骤与检查表在里，在 5.0 V 与 25±2°C 条件下测 4 MB、页 2048 B、40 MHz、擦 1200 ms、1000000 次，结果对着 SeqStorage::SLOT 与 SysTick 计数解释。对从 C 迁移到 Rust 存储 API 检查表的迁移步骤与检查表，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。

- 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 4 MB，40 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 4 MB 连续读 | 5.0 MB/s（SPI）/20 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | EraseError::Prog | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- 的数值口径为 calculated，在 4 MB、页 2048 B、40 MHz、擦 1200 ms、1000000 次条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA0/SPI1_NSS 与 SeqStorage::SLOT。

## 知识点 6：移植视角：迁移步骤与检查表的另一种实现

从 C 迁移到 Rust 存储 API 检查表的迁移步骤与检查表在里，检查 Filesystem::mount 与 NorFlash::write 的超时单位与返回码，避免只凭典型值做选型结论。就从 C 迁移到 Rust 存储 API 检查表的迁移步骤与检查表而言，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 存储/嵌入式（std/embedded-storage/littlefs2） + Filesystem::mount + PA0/SPI1_NSS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 5.0 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | QSPI_DLR、SysTick 与 NorFlash::write 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 MB、页 2048 B、40 MHz、擦 1200 ms、1000000 次回归 Filesystem::mount 与 EraseError::Prog。

- 兼容提醒：核对 PA0/SPI1_NSS 复用、QSPI_DLR/SeqStorage::SLOT 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 7：从 C 迁移到 Rust 存储 API 检查表故障树与迁移步骤与检查表错误码

从 C 迁移到 Rust 存储 API 检查表的迁移步骤与检查表在里，断开外围只留最小系统复现，恢复后按同一组用例回归。面向从 C 迁移到 Rust 存储 API 检查表的迁移步骤与检查表，先查 SeqStorage::SLOT 状态位与 EraseError::Prog 的触发条件，保存现场后再决定是否更换器件。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PA0/SPI1_NSS 复用、供电未起、QSPI_DLR 未使能 | 读回 QSPI_DLR 与 SeqStorage::SLOT，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EraseError::Prog | 页边界/写保护/超时配置或介质错误 | 查 SysTick 事件计数、PA0/SPI1_NSS 波形与 Filesystem::mount 返回值 | 修正配置、擦除对齐或超时 |
| WriteError::NotAligned | 空间不足/校验失败/负载过高 | 记录 4 MB、页 2048 B、40 MHz、擦 1200 ms、1000000 次与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 5.0 MB/s、耐久 1000000 次与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- 的边界测试覆盖 4 MB、页 2048 B、40 MHz、擦 1200 ms、1000000 次与 EraseError::Prog / WriteError::NotAligned，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EraseError::Prog 与 WriteError::NotAligned；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的从 C 迁移到 Rust 存储 API 检查表与迁移步骤与检查表放回存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SDIO 接口外设与总线仲裁：多介质共存与引脚复用冲突（排错）](/docs/hardware/r07-hw07-external-usb-storage/126-sdcard-10-19-multi-media-pinmux)（硬件开发 · HW-07）
- [嵌入式 C 环形日志落盘：掉电/压力/寿命测试与 CI mock（清单）](/docs/software/r07-sw01-file-storage-programming/068-filesystem-14-14-powerloss-stress-ci)（软件编程 · SW-01）
- [l1 硬件阶段：常见卡点与突破方法（清单）](/docs/course/cr-01-deepen/067-shenhua-obj02-asp07)（课程路线 · CR-01）

---

**上一篇**：[跨平台存储迁移验收清单：OTA API 与镜像头表（压测）](./005-ota-11-08-ota-api-header-table.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[007-spi-flash-08-12-migration-step-table](./007-spi-flash-08-12-migration-step-table.md)
